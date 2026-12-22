<?php
// Przyklejony nagłówek po lewej, wiersze cen z kropkowym wypełnieniem po prawej.
// Dane: id, ton, h2, tekst, pozycje[[nazwa, cena]], link[tekst, href]
function s_lista_cen(array $d): string {
    $id = e($d['id']);
    $o = '<section class="lc sekcja ' . e($d['ton'] ?? 'ton-kolor') . '" id="' . $id . '" aria-labelledby="' . $id . '-t"><div class="container lc__grid"><div class="lc__side"><h2 id="' . $id . '-t">' . hn($d['h2']) . '</h2><p>' . e($d['tekst']) . '</p>'
       . '<p class="akcje"><a class="btn" href="' . e($d['link'][1]) . '">' . e($d['link'][0]) . '</a></p></div><ul class="lc__rows" role="list">';
    foreach ($d['pozycje'] as [$n, $c]) { $o .= '<li><span class="lc__n">' . e($n) . '</span><span class="lc__dots" aria-hidden="true"></span><span class="cena" data-assumed>' . cena($c) . '</span></li>'; }
    return $o . '</ul></div></section>';
}
