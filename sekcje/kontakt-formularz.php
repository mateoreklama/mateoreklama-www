<?php
// Formularz zapytania na stronie kontaktu: lewa kolumna H2 + lead + godziny odpowiedzi, prawa kolumna pola (imię, telefon, e-mail, opis, zgoda-informacja).
// Wysyłka: POST /kontakt.php (honeypot firma_www, przekierowanie na /dziekujemy). We wzorze demo formularz jest zablokowany (data-demo).
// Dane: id? (domyślnie zapytanie), ton?, h2, lead, notka?, przycisk?, etykieta? (etykieta pola wiadomości, pod branżę)
function s_kontakt_formularz(array $d): string {
    $pole = fn($id, $etyk, $typ, $extra = '') => '<p class="kf__p"><label for="' . $id . '">' . $etyk . '</label><input id="' . $id . '" name="' . $id . '" type="' . $typ . '" ' . $extra . '></p>';
    return '<section id="' . e($d['id'] ?? 'zapytanie') . '" class="kf sekcja ' . e($d['ton'] ?? 'ton-jasny') . '"><div class="container kf__grid">'
        . '<div class="kf__txt"><h2>' . hn($d['h2']) . '</h2><p class="kf__lead">' . e($d['lead']) . '</p>' . (!empty($d['notka']) ? '<p class="notka" data-assumed>' . e($d['notka']) . '</p>' : '') . '</div>'
        . '<form class="kf__form" method="post" action="/kontakt.php">'
        . $pole('imie', 'Imię i nazwisko', 'text', 'required autocomplete="name"')
        . $pole('telefon', 'Telefon', 'tel', 'required inputmode="tel" autocomplete="tel" pattern="[0-9 +()\\-]{6,40}"')
        . $pole('email', 'E-mail (nieobowiązkowo)', 'email', 'autocomplete="email"')
        . '<p class="kf__p"><label for="wiadomosc">' . e($d['etykieta'] ?? 'Czego potrzebujesz?') . '</label><textarea id="wiadomosc" name="wiadomosc" rows="4" maxlength="4000"></textarea></p>'
        . '<p class="kf__pot" aria-hidden="true"><label for="firma_www">Nie wypełniaj</label><input id="firma_www" name="firma_www" type="text" tabindex="-1" autocomplete="off"></p>'
        . '<p class="kf__zgoda">Dane z formularza wykorzystamy tylko do odpowiedzi na zapytanie. <a href="/polityka-prywatnosci">Polityka prywatności</a>.</p>'
        . '<p class="kf__akcja"><button class="btn" type="submit">' . e($d['przycisk'] ?? 'Wyślij zapytanie') . '</button></p>'
        . '<p class="kf__stat" role="status" aria-live="polite"></p></form></div></section>';
}
