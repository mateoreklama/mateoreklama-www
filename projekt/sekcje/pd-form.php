<?php
// Formularze: kontakt, projekt (zapytanie z cennika), brief (wycena strony). Wysyłka: kontakt.php (VPS).
function pf_pole(string $id, string $lab, string $typ = 'text', bool $req = false, string $auto = ''): string {
    $a = ' id="f-' . $id . '" name="' . $id . '"' . ($req ? ' required' : '') . ($auto ? ' autocomplete="' . $auto . '"' : '');
    $in = $typ === 'textarea' ? '<textarea' . $a . ' rows="4" maxlength="2000"></textarea>' : '<input type="' . $typ . '"' . $a . ' maxlength="160">';
    return '<p class="pf-p' . ($typ === 'textarea' ? ' pf-sz' : '') . '"><label for="f-' . $id . '">' . e($lab) . ($req ? '' : ' <span>(opcjonalnie)</span>') . '</label>' . $in . '</p>';
}
function pf_grupa(string $name, string $leg, array $opcje, bool $wiele = false): string {
    $o = ''; foreach ($opcje as $i => $v) $o .= '<label for="f-' . $name . '-' . $i . '"><input id="f-' . $name . '-' . $i . '" type="' . ($wiele ? 'checkbox' : 'radio') . '" name="' . $name . ($wiele ? '[]' : '') . '" value="' . e($v) . '"> <span>' . e($v) . '</span></label>';
    return '<fieldset class="pf-gr pf-sz"><legend>' . e($leg) . '</legend><div>' . $o . '</div></fieldset>';
}
function s_pd_form(array $d, array $p): string {
    global $S; $f = $S['firma']; $typ = $d['form'];
    $pola = pf_pole('name', 'Imię i nazwisko lub firma', 'text', true, 'name') . pf_pole('email', 'E-mail', 'email', true, 'email') . pf_pole('phone', 'Telefon', 'tel', false, 'tel');
    if ($typ === 'kontakt') $pola .= pf_pole('message', 'Wiadomość', 'textarea', true);
    if ($typ === 'projekt') $pola .= pf_pole('termin', 'Na kiedy') . pf_grupa('rodzaj', 'Czego potrzebujesz', ['Logo', 'Identyfikacja wizualna', 'Wizytówka', 'Ulotka lub menu', 'Plakat, rollup, baner', 'Projekt na samochód', 'Grafiki social media', 'Inne']) . pf_pole('message', 'Opisz projekt: branża, styl, format, teksty', 'textarea', true);
    if ($typ === 'brief') $pola = '<h3 class="pf-sz">1. Firma i cel strony</h3>' . pf_pole('firma', 'Nazwa firmy lub projektu', 'text', true, 'organization') . pf_pole('branza', 'Czym się zajmujesz?')
        . pf_grupa('cele', 'Co ma osiągać strona?', ['Sprzedaż produktów lub usług', 'Budowanie wizerunku marki', 'Pozyskiwanie zapytań', 'Prezentacja firmy', 'Blog', 'Portfolio'], true)
        . '<h3 class="pf-sz">2. Rodzaj i wielkość</h3>' . pf_grupa('rodzaj', 'Rodzaj strony', ['Wizytówka (one page)', 'Strona firmowa', 'Sklep internetowy', 'Landing page', 'Blog lub portal', 'Nie wiem jeszcze']) . pf_grupa('wielkosc', 'Liczba podstron', ['1', '2–5', '6–15', 'Powyżej 15', 'Nie wiem jeszcze'])
        . '<h3 class="pf-sz">3. Wygląd i funkcje</h3>' . pf_grupa('styl', 'Styl', ['Minimalistyczny, nowoczesny', 'Poważny', 'Kreatywny', 'Ciepły', 'Bez preferencji']) . pf_pole('kolory', 'Kolory marki') . pf_grupa('funkcje', 'Funkcje', ['Formularz kontaktowy', 'Blog', 'Galeria', 'Mapa', 'Sklep', 'Rezerwacje', 'Newsletter', 'Kilka języków', 'Samodzielna edycja', 'SEO'], true)
        . '<h3 class="pf-sz">4. Treści, termin, budżet</h3>' . pf_grupa('tresci', 'Kto przygotuje teksty i zdjęcia?', ['Ja lub mój zespół', 'MATEOREKLAMA', 'Jeszcze nie wiem']) . pf_grupa('domena', 'Domena i hosting', ['Mam oba', 'Mam tylko domenę', 'Nie mam', 'Nie wiem']) . pf_grupa('termin', 'Termin', ['Do 1 miesiąca', '1–3 miesiące', 'Powyżej 3 miesięcy', 'Elastyczny']) . pf_grupa('budzet', 'Budżet', ['Do 2 000 zł', '2 000–5 000 zł', '5 000–15 000 zł', 'Powyżej 15 000 zł', 'Wolę nie podawać'])
        . '<h3 class="pf-sz">5. Gdzie wysłać wycenę?</h3>' . $pola . pf_pole('message', 'Coś jeszcze? Np. adres obecnej strony', 'textarea');
    $form = '<form class="pf" method="post" action="/kontakt.php" id="formularz"><input type="hidden" name="form" value="' . $typ . '"><input type="hidden" name="t" value="">' . $pola
        . '<p class="pf-hp" aria-hidden="true"><label for="f-website">Nie wypełniaj</label><input type="text" id="f-website" name="website" tabindex="-1" autocomplete="off"></p>'
        . '<p class="pf-zg pf-sz"><label for="f-consent"><input id="f-consent" type="checkbox" name="consent" value="1" required> <span>Zgadzam się na przetwarzanie danych, żeby dostać odpowiedź. Szczegóły w <a href="/polityka-prywatnosci/">polityce prywatności</a>.</span></label></p>'
        . '<p class="pf-sz"><button class="b" type="submit">' . e($d['przycisk']) . '</button></p><p class="pf-st pf-sz" role="status"></p></form>';
    $bok = '';
    if ($typ !== 'brief') $bok = '<address class="pf-bok"><p>' . ikona('phone') . ' <a href="tel:' . $f['telefon_tel'] . '">' . nowrap($f['telefon']) . '</a></p><p>' . ikona('envelope-simple') . ' <a href="mailto:' . $f['email'] . '">' . e($f['email']) . '</a></p><p>' . ikona('map-pin') . ' <span>' . e($f['ulica']) . ', ' . e($f['kod'] . ' ' . $f['miasto']) . '</span></p><p>' . e($d['uwaga']) . '</p><p class="pf-soc"><a href="' . $f['same_as'][0] . '" aria-label="Facebook">' . ikona('facebook-logo') . '</a><a href="' . $f['same_as'][1] . '" aria-label="Instagram">' . ikona('instagram-logo') . '</a><a href="' . $f['same_as'][2] . '" aria-label="TikTok">' . ikona('tiktok-logo') . '</a></p></address>';
    return '<section class="sek pfs' . ($bok ? '' : ' pfs--1') . '" aria-labelledby="pf-h"><div class="wew pfs-g"><div>' . (empty($d['h1']) ? '' : crumbs($p['breadcrumb']) . '<h1 class="pfs-h1">' . e($d['h1']) . '</h1>') . '<h2 id="pf-h">' . e($d['h2']) . '</h2><p class="lead">' . e($d['tekst']) . '</p>' . $bok . '</div>' . $form . '</div></section>';
}
