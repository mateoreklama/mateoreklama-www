<?php
function s_wl_uslugi(array $d): string {
    $o = '';
    foreach ($d['lista'] as $u) {
        [$n, $opis, $h] = $u;
        $o .= '<li><a href="' . $h . '"><span>' . e($n) . '</span><small>' . e($opis) . '</small><i>' . ikona('arrow-right') . '</i></a>'
            . (empty($u[3]) ? '' : '<p class="ul-x"><a class="ul-xa" href="' . $u[3][1] . '">' . e($u[3][0]) . ' ' . ikona('arrow-right') . '</a></p>') . '</li>';
    }
    return '<section class="sek ul" aria-labelledby="ul-h"><h2 id="ul-h">' . e($d['h2']) . '</h2><ul>' . $o . '</ul></section>';
}
