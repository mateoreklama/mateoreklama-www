<?php
function s_pd_pakiety(array $d): string {
    $o = '';
    foreach ($d['pakiety'] as [$n, $cena, $tag, $op, $pkt]) {
        $li = ''; foreach ($pkt as $x) $li .= '<li>' . e($x) . '</li>';
        $o .= '<li' . ($n === 'Opiekun' ? ' class="pk-on"' : '') . '><p class="pk-t">' . e($tag) . '</p><h3>' . e($n) . '</h3><p class="pk-c"><b class="metka">' . e($cena) . ' zł</b> <span>netto/mies.</span></p><p>' . e($op) . '</p><ul class="bl-l">' . $li . '</ul><a class="lk" href="/kontakt/#formularz">Wybieram ' . e($n) . ' ' . ikona('arrow-right') . '</a></li>';
    }
    return '<section class="sek pk" aria-labelledby="pk-h"><div class="wew"><h2 id="pk-h">' . e($d['h2']) . '</h2><ul class="pk-s">' . $o . '</ul><p class="lead">' . e($d['dopisek']) . '</p></div></section>';
}
