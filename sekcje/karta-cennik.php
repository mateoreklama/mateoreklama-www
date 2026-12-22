<?php
// Cennik: ciemna karta z grupami i kropkowymi wierszami, obok zdjęcie i notka z przyciskiem. Czyta $S['uslugi'].
// Dane: foto, alt, notka_h, notka, akcja[tekst, href]
function s_karta_cennik(array $d): string {
    global $S;
    $o = '<section class="kc sekcja ton-jasny"><div class="container kc__grid"><div class="kc__karta ton-ciemny">';
    foreach ($S['uslugi'] as $g) {
        $o .= '<h2 class="kc__h">' . e($g['nazwa']) . '</h2><table class="kc__t"><caption class="sr-only">Cennik: ' . e($g['nazwa']) . '</caption><thead class="sr-only"><tr><th scope="col">Usługa</th><th scope="col">Cena</th></tr></thead><tbody>';
        foreach ($g['pozycje'] as [$n, $op, $c]) { $o .= '<tr><th scope="row">' . e($n) . '</th><td class="cena" data-assumed>' . cena($c) . '</td></tr>'; }
        $o .= '</tbody></table>';
    }
    return $o . '</div><aside class="kc__aside" aria-label="Uwagi do cennika"><div class="kc__foto">' . pic($d['foto'], $d['alt'], '(min-width: 900px) 640px, 100vw') . '</div>'
        . '<div class="kc__note ton-plaski"><h2>' . e($d['notka_h']) . '</h2><p>' . e($d['notka']) . '</p><p class="akcje"><a class="btn" href="' . e($d['akcja'][1]) . '">' . e($d['akcja'][0]) . '</a></p></div></aside></div></section>';
}
