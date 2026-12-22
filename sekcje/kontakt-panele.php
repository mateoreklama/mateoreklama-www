<?php
// Trzy panele: godziny (jasny), kontakt (ciemny), zdjęcie w łuku.
// Dane: foto, alt, godziny_notka, kontakt_h, kontakt_tekst
function s_kontakt_panele(array $d): string {
    global $S; $f = $S['firma'];
    $h = '<dl class="kpn__hours">'; foreach ($f['godziny'] as [$a, $b]) { $h .= '<div><dt>' . e($a) . '</dt><dd>' . e($b) . '</dd></div>'; } $h .= '</dl>';
    return '<section class="kpn sekcja ton-jasny"><div class="container kpn__grid">'
        . '<div class="kpn__p ton-plaski"><h2>Godziny pracy</h2>' . $h . '<p class="notka" data-assumed>' . e($d['godziny_notka']) . '</p></div>'
        . '<div class="kpn__p ton-ciemny"><h2>' . e($d['kontakt_h']) . '</h2><p><a class="kpn__mail" href="mailto:' . $f['email'] . '">' . e($f['email']) . '</a></p><p class="notka">' . e($d['kontakt_tekst']) . '</p>'
        . '<p class="akcje"><a class="btn" href="tel:' . $f['telefon_tel'] . '">Zadzwoń</a> <a class="btn btn--obrys" href="mailto:' . $f['email'] . '">Napisz maila</a></p></div>'
        . '<div class="kpn__foto">' . pic($d['foto'], $d['alt'], '(min-width: 900px) 560px, 100vw') . '</div></div></section>';
}
