<?php
function s_wl_uslugi(array $d): string {
    $o = '';
    foreach ($d['lista'] as [$n, $opis, $h]) { $o .= '<li><a href="' . $h . '"><span>' . e($n) . '</span><small>' . e($opis) . '</small></a></li>'; }
    return '<section class="sek ul" aria-labelledby="ul-h"><h2 id="ul-h">' . e($d['h2']) . '</h2><ul>' . $o . '</ul></section>';
}
