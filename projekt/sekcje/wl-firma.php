<?php
function s_wl_firma(array $d): string {
    $w = ''; foreach ($d['ceny'] as [$u, $c]) { $w .= '<tr><th scope="row">' . e($u) . '</th><td><span class="metka">' . nowrap($c) . '</span></td></tr>'; }
    return '<section class="sek fi" id="o-firmie" aria-labelledby="fi-h"><div class="wew fi-g"><div><h2 id="fi-h">' . e($d['h2']) . '</h2><p class="lead">' . e($d['tekst']) . '</p><h3>' . e($d['h3']) . '</h3><p class="lead">' . e($d['kto']) . '</p><a class="lk" href="/o-nas/">Więcej o firmie ' . ikona('arrow-right') . '</a></div>'
    . '<div class="fi-c"><h3>' . e($d['ceny_h']) . '</h3><p>' . e($d['ceny_t']) . '</p><table class="tabela"><caption class="sr-only">Ceny netto</caption><tbody>' . $w . '</tbody></table><a class="lk" href="/cennik-projekty-graficzne/">Pełny cennik projektów graficznych ' . ikona('arrow-right') . '</a></div></div></section>';
}
