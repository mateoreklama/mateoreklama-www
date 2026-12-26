<?php
/* Obsługa formularzy mateoreklama.pl (kontakt, projekt, brief): walidacja, antyspam bez cookies, wysyłka SMTP z kontakt@ i autoodpowiedź dla klienta.
   Nic nie jest zapisywane na serwerze poza licznikami limitów (skrót adresu IP lub e-maila, bez treści wiadomości). */
declare(strict_types=1);

header('X-Robots-Tag: noindex, nofollow');
header('Cache-Control: no-store');

const MIN_AGE = 4;            // sekundy od pobrania tokenu (boty wysyłają natychmiast)
const MAX_AGE = 7200;         // token ważny 2 godziny, jednorazowy
const LIMIT_IP = 3;           // wysyłek z jednego IP (IPv6: z jednej sieci /64) na godzinę
const LIMIT_IP_DAY = 6;       // i na dobę
const LIMIT_GLOBAL_HOUR = 12; // wszystkich wysyłek z formularzy na godzinę (zatrzymuje boty zmieniające adresy IP)
const LIMIT_GLOBAL_DAY = 40;  // i na dobę
const LIMIT_MAIL_REPLY = 5;   // autoodpowiedzi na jeden adres na godzinę (limit IP i tak ogranicza nadużycia)

$cfgFile = __DIR__ . '/_form/config.php';
$cfg = is_file($cfgFile) ? require $cfgFile : null;
$json = str_contains($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json');

function out(bool $json, array $data, int $code = 200, string $html = ''): never {
    http_response_code($code);
    if ($json) {
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode($data, JSON_UNESCAPED_UNICODE);
    } else {
        header('Content-Type: text/html; charset=utf-8');
        $m = htmlspecialchars((string)($data['message'] ?? 'Błąd'), ENT_QUOTES, 'UTF-8');
        echo '<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8"><meta name="robots" content="noindex"><title>Formularz</title></head><body><p>' . $m
            . ' <a href="mailto:biuro@mateoreklama.pl">biuro@mateoreklama.pl</a></p><p><a href="/kontakt/">Wróć do formularza</a></p></body></html>';
    }
    exit;
}

function clean(mixed $v, int $max): string {
    $v = is_string($v) ? $v : '';
    $v = str_replace(["\r", "\0"], '', $v);
    $v = trim(preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F]/u', '', $v) ?? '');
    return mb_substr($v, 0, $max, 'UTF-8');
}
function oneLine(string $v): string { return trim(preg_replace('/\s+/u', ' ', $v) ?? ''); }

/* Token: czas.losowy_numer.podpis. Numer sprawia, że token da się zużyć tylko raz (bot nie wyśle tysiąca wiadomości jednym tokenem). */
function makeToken(string $secret): string {
    $t = time() . '.' . bin2hex(random_bytes(8));
    return $t . '.' . hash_hmac('sha256', $t, $secret);
}
/* Zwraca [wiek w sekundach, numer] albo null, gdy token jest sfałszowany. */
function parseToken(string $token, string $secret): ?array {
    if (!preg_match('/^(\d{9,12})\.([0-9a-f]{16})\.([0-9a-f]{64})$/', $token, $m)) return null;
    if (!hash_equals(hash_hmac('sha256', $m[1] . '.' . $m[2], $secret), $m[3])) return null;
    return [time() - (int)$m[1], $m[2]];
}

/* Katalog liczników: najpierw _form/data (zamknięty w .htaccess), a gdy nie da się go zapisać, katalog tymczasowy systemu. */
function storeDir(): string {
    static $dir = null;
    if ($dir !== null) return $dir;
    foreach ([__DIR__ . '/_form/data', sys_get_temp_dir() . '/mr-form'] as $d) {
        if (!is_dir($d)) @mkdir($d, 0700, true);
        if (is_dir($d) && is_writable($d)) return $dir = $d;
    }
    error_log('[kontakt] brak katalogu zapisu dla limitów, limity nie działają');
    return $dir = '';
}

/* Licznik w pliku: zapisuje tylko skrót klucza i czasy. Zwraca true, gdy limit w oknie nie jest przekroczony. */
function hit(string $key, int $limit, string $secret, bool $count = true, int $window = 3600): bool {
    $dir = storeDir();
    if ($dir === '') return true;
    $f = $dir . '/' . hash_hmac('sha256', $key, $secret);
    $now = time();
    $times = [];
    if (is_file($f)) {
        foreach (explode(',', (string)@file_get_contents($f)) as $x) if ($x !== '' && $now - (int)$x < $window) $times[] = (int)$x;
    }
    if (count($times) >= $limit) return false;
    if ($count) { $times[] = $now; @file_put_contents($f, implode(',', $times), LOCK_EX); }
    return true;
}

/* Zużycie tokenu: plik tworzony atomowo, drugi raz ten sam numer się nie uda. Przy okazji sprząta stare znaczniki. */
function claimToken(string $nonce, string $secret): bool {
    $dir = storeDir();
    if ($dir === '') return true;
    $fh = @fopen($dir . '/u-' . hash_hmac('sha256', $nonce, $secret), 'x');
    if ($fh === false) return false;
    fclose($fh);
    if (random_int(1, 20) === 1) foreach ((array)glob($dir . '/u-*') as $old) if (filemtime($old) < time() - MAX_AGE - 600) @unlink($old);
    return true;
}

/* IP jako klucz limitu; IPv6 skrócone do sieci /64, bo jeden abonent ma ich miliardy. */
function ipKey(string $ip): string {
    if (str_contains($ip, ':')) {
        $b = @inet_pton($ip);
        if ($b !== false) return 'v6:' . bin2hex(substr($b, 0, 8));
    }
    return 'v4:' . $ip;
}

/* Bot nie dostaje informacji, co go zatrzymało: udajemy sukces, a powód zapisujemy w logu serwera (bez danych osobowych). */
function drop(bool $json, string $reason, string $form): never {
    error_log('[kontakt] odrzucono: ' . $reason . ' (formularz: ' . $form . ')');
    out($json, ['ok' => true]);
}

if (!$cfg) out($json, ['ok' => false, 'message' => 'Formularz nie jest jeszcze skonfigurowany. Napisz do nas na'], 503);
$secret = (string)$cfg['secret'];

if ($_SERVER['REQUEST_METHOD'] === 'GET') {
    if (isset($_GET['token'])) out(true, ['t' => makeToken($secret)]);
    out($json, ['ok' => false, 'message' => 'Użyj formularza na stronie.'], 405);
}
if ($_SERVER['REQUEST_METHOD'] !== 'POST') out($json, ['ok' => false, 'message' => 'Niedozwolona metoda.'], 405);

$form = in_array($_POST['form'] ?? '', ['brief', 'projekt'], true) ? $_POST['form'] : 'kontakt';

/* 1. Pułapka na boty. */
if (clean($_POST['website'] ?? '', 200) !== '') drop($json, 'wypelnione pole pulapki', $form);
/* 2. Pochodzenie żądania: przeglądarka przy POST zawsze wysyła Origin (lub Referer) ze stroną, na której jest formularz.
   Skrypty bez przeglądarki (curl, boty) zwykle nie wysyłają nic albo obcą domenę. */
$host = strtolower(preg_replace('/:\d+$/', '', (string)($_SERVER['HTTP_HOST'] ?? '')) ?? '');
$from = (string)($_SERVER['HTTP_ORIGIN'] ?? '');
if ($from === '' || $from === 'null') $from = (string)($_SERVER['HTTP_REFERER'] ?? '');
$fromHost = strtolower((string)(parse_url($from, PHP_URL_HOST) ?? ''));
if ($fromHost === '' || $fromHost !== $host) {
    error_log('[kontakt] odrzucono: obce lub brak Origin/Referer (formularz: ' . $form . ')');
    out($json, ['ok' => false, 'message' => 'Nie udało się wysłać formularza z tej strony. Napisz do nas na'], 403);
}

/* 3. Token czasu: wymagany w obu formularzach (pobiera go skrypt strony, wymaga JavaScriptu), podpisany, jednorazowy, ważny od MIN_AGE do MAX_AGE. */
$token = clean($_POST['t'] ?? '', 100);
if ($token === '') out($json, ['ok' => false, 'message' => 'Formularz wymaga włączonego JavaScriptu. Włącz go albo napisz do nas na'], 400);
$tk = parseToken($token, $secret);
if ($tk === null || $tk[0] > MAX_AGE || $tk[0] < 0) out($json, ['ok' => false, 'message' => 'Formularz wygasł. Odśwież stronę i wyślij ponownie.'], 400);
[$age, $nonce] = $tk;
if ($age < MIN_AGE) out($json, ['ok' => false, 'message' => 'Za szybko. Spróbuj jeszcze raz za chwilę.'], 429);

/* 4. Limity: z jednego adresu oraz łączny (boty zmieniające IP). */
$ip = ipKey($_SERVER['REMOTE_ADDR'] ?? '0');
if (!hit('ip:' . $ip, LIMIT_IP, $secret, false) || !hit('ipd:' . $ip, LIMIT_IP_DAY, $secret, false, 86400)) {
    out($json, ['ok' => false, 'message' => 'Wysłano już kilka wiadomości z tego adresu. Spróbuj później albo napisz na'], 429);
}
if (!hit('global:h', LIMIT_GLOBAL_HOUR, $secret, false) || !hit('global:d', LIMIT_GLOBAL_DAY, $secret, false, 86400)) {
    error_log('[kontakt] limit lacznej liczby wysylek, mozliwy atak');
    out($json, ['ok' => false, 'message' => 'Formularz jest chwilowo przeciążony. Spróbuj później albo napisz na'], 429);
}

/* Walidacja. */
$err = [];
$name = oneLine(clean($_POST['name'] ?? '', 120));
$email = oneLine(clean($_POST['email'] ?? '', 120));
$phone = oneLine(clean($_POST['phone'] ?? '', 30));
$message = clean($_POST['message'] ?? '', 2000);
if ($name === '') $err['name'] = 'Uzupełnij imię i nazwisko lub firmę.';
if (!filter_var($email, FILTER_VALIDATE_EMAIL) || preg_match('/[\r\n,;<>]/', $email)) $err['email'] = 'Podaj poprawny adres e-mail.';
if ($phone !== '' && !preg_match('/^[0-9+()\s-]{6,30}$/', $phone)) $err['phone'] = 'Telefon może zawierać cyfry, spacje, plus i myślnik.';
if (($_POST['consent'] ?? '') !== '1') $err['consent'] = 'Zaznacz zgodę, żeby wysłać formularz.';
if ($form !== 'brief' && mb_strlen($message, 'UTF-8') < 5) $err['message'] = 'Napisz, w czym możemy pomóc.';
if ($err) out($json, ['ok' => false, 'errors' => $err], 422);

/* Pozostałe pola briefu i zapytania o projekt. */
$pola = ['firma' => 'Firma', 'branza' => 'Branża', 'cele' => 'Cele', 'rodzaj' => 'Rodzaj', 'wielkosc' => 'Liczba podstron', 'styl' => 'Styl', 'kolory' => 'Kolory', 'inspiracje' => 'Strony, które się podobają', 'edycja' => 'Kto zmienia treści', 'funkcje' => 'Funkcje', 'tresci' => 'Treści', 'domena' => 'Domena i hosting', 'termin' => 'Termin', 'budzet' => 'Budżet'];
$extra = '';
foreach ($pola as $k => $label) {
    $v = $_POST[$k] ?? '';
    if (is_array($v)) $v = implode(', ', array_map(fn($x) => oneLine(clean($x, 100)), array_slice($v, 0, 20)));
    else $v = oneLine(clean($v, 200));
    if ($v !== '') $extra .= $label . ': ' . $v . "\n";
}

/* Filtr linków i powtórek. */
$linkRe = '~(?:https?://|www\.|[a-z0-9-]+\.(?:com|net|org|ru|xyz|top|click|site|online|shop)\b)~i';
if (preg_match($linkRe, $name)) drop($json, 'adres w polu imie', $form);
if (preg_match_all('~(?:https?://|www\.)~i', $message . ' ' . $extra) > 1) out($json, ['ok' => false, 'message' => 'Wiadomość zawiera zbyt wiele linków. Napisz do nas na'], 422);
$dupKey = 'dup:' . sha1(mb_strtolower(oneLine($name . '|' . $message . '|' . $extra), 'UTF-8'));
if (!hit($dupKey, 1, $secret, false, 86400)) drop($json, 'powtorzona tresc', $form);

if (!claimToken($nonce, $secret)) out($json, ['ok' => false, 'message' => 'Formularz wygasł. Odśwież stronę i wyślij ponownie.'], 400);
hit('ip:' . $ip, LIMIT_IP, $secret);
hit('ipd:' . $ip, LIMIT_IP_DAY, $secret, true, 86400);
hit('global:h', LIMIT_GLOBAL_HOUR, $secret);
hit('global:d', LIMIT_GLOBAL_DAY, $secret, true, 86400);

require __DIR__ . '/_form/phpmailer/Exception.php';
require __DIR__ . '/_form/phpmailer/PHPMailer.php';
require __DIR__ . '/_form/phpmailer/SMTP.php';

$tytul = ['kontakt' => 'Wiadomość', 'projekt' => 'Zapytanie o projekt', 'brief' => 'Brief strony'][$form];
try {
    $m = new PHPMailer\PHPMailer\PHPMailer(true);
    $m->CharSet = 'UTF-8';
    $m->isSMTP();
    $m->Host = (string)$cfg['host'];
    $m->Port = (int)$cfg['port'];
    $m->SMTPAuth = (string)$cfg['pass'] !== '';
    $m->Username = (string)$cfg['user'];
    $m->Password = (string)$cfg['pass'];
    $sec = (string)($cfg['secure'] ?? 'tls');
    $m->SMTPSecure = in_array($sec, ['ssl', 'tls'], true) ? $sec : '';
    $m->SMTPAutoTLS = $sec !== '';
    $m->Timeout = 10;
    $m->setFrom((string)$cfg['user'], 'Formularz mateoreklama.pl');
    $m->addAddress((string)$cfg['to']);
    $m->addReplyTo($email, $name);
    $m->Subject = $tytul . ' ze strony: ' . $name;
    $m->Body = "Imię i nazwisko lub firma: " . $name . "\nE-mail: " . $email . ($phone !== '' ? "\nTelefon: " . $phone : '') . "\n" . $extra . ($message !== '' ? "\nWiadomość:\n" . $message . "\n" : '') . "\n---\n" . date('Y-m-d H:i');
    $m->send();
} catch (Throwable $e) {
    out($json, ['ok' => false, 'message' => 'Nie udało się wysłać wiadomości. Napisz do nas bezpośrednio na'], 502);
}
hit($dupKey, 1, $secret, true, 86400);
if ($json) out(true, ['ok' => true]);
header('Location: /dziekujemy', true, 303);
