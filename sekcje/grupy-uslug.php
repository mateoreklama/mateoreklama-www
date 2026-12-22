<?php
// Grupy usług z $S['uslugi']: duży numer, opis, wiersze z ceną; zdjęcie przyklejone, naprzemiennie z lewej i prawej, tony naprzemienne.
// Dane: (brak, czyta $S['uslugi']: [{id, nazwa, h2, opis, foto, alt, pozycje[[nazwa, opis, cena]]}])
function s_grupy_uslug(array $d): string {
    global $S;
    $o = '';
    foreach ($S['uslugi'] as $i => $g) {
        $id = e($g['id']);
        $o .= '<section class="gu sekcja ' . ($i % 2 ? 'ton-plaski gu--r' : 'ton-jasny') . '" id="' . $id . '" aria-labelledby="' . $id . '-t"><div class="container gu__grid">'
            . '<div class="gu__foto gu__ksz' . ($i % 3) . '">' . pic($g['foto'], $g['alt'], '(min-width: 900px) 840px, 100vw') . '</div>'
            . '<div class="gu__body"><span class="gu__n" aria-hidden="true">' . nn($i) . '</span><h2 id="' . $id . '-t">' . e($g['h2']) . '</h2><p>' . e($g['opis']) . '</p><ul class="gu__rows" role="list">';
        foreach ($g['pozycje'] as [$n, $op, $c]) { $o .= '<li><div><h3>' . e($n) . '</h3><p>' . e($op) . '</p></div><span class="cena" data-assumed>' . cena($c) . '</span></li>'; }
        $o .= '</ul></div></div></section>';
    }
    return $o;
}
