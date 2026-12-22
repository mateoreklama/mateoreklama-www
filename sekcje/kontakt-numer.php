<?php
// Nagłówek strony kontaktu: okruszki, H1, lead i gigantyczny numer telefonu jako główny element; pod nim e-mail i obszar działania.
// Dane: ton?   (h1/lead/breadcrumb ze strony)
function s_kontakt_numer(array $d, array $p): string {
    global $S; $f = $S['firma'];
    return '<section class="kn ' . e($d['ton'] ?? 'ton-ciemny') . '"><div class="container">' . crumbs($p['breadcrumb']) . '<h1>' . e($p['h1']) . '</h1><p class="kn__lead">' . e($p['lead']) . '</p>'
        . '<a class="kn__num" href="tel:' . $f['telefon_tel'] . '"><span class="sr-only">Zadzwoń: </span>' . nowrap($f['telefon']) . '</a>'
        . '<p class="kn__row"><a class="strzalka" href="mailto:' . $f['email'] . '">' . e($f['email']) . '</a><span>' . e($f['adres_krotki']) . '</span></p></div></section>';
}
