<?php
// Zakończenie: duży nagłówek i tekst po lewej, po prawej kredowa karta z telefonem i mailem, pod spodem przyciski.
// Dane: id, ton, h2, tekst, akcje (tel i mailto)
function s_kontakt_kolor(array $d): string {
    global $S;
    $id = e($d['id']);
    $f = $S['firma'];
    return '<section class="kk sekcja ' . e($d['ton'] ?? 'ton-ciemny') . '" id="' . $id . '" aria-labelledby="' . $id . '-t"><div class="container kk__grid"><div><h2 id="' . $id . '-t">' . hn($d['h2']) . '</h2><p>' . e($d['tekst']) . '</p>' . akcje($d['akcje']) . '</div>'
        . '<div class="kk__card"><p class="kk__tel">' . tel_link('tel') . '</p><p><a class="kk__mail" href="mailto:' . e($f['email']) . '">' . e($f['email']) . '</a></p><p class="kk__hours">' . e(($f['godziny'][0][0] ?? '') . ', ' . ($f['godziny'][0][1] ?? '')) . '</p></div></div></section>';
}
