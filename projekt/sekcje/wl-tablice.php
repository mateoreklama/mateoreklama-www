<?php
function s_wl_tablice(array $d): string {
    $o = ''; foreach ($d['lista'] as [$ik, $t, $op]) { $o .= '<li><div><span class="kolo">' . ikona($ik) . '</span><h3>' . e($t) . '</h3><p>' . e($op) . '</p></div></li>'; }
    return '<section class="sek tb" aria-labelledby="tb-h"><div class="wew"><h2 id="tb-h">' . e($d['h2']) . '</h2><ul class="tb-l">' . $o . '</ul></div></section>';
}
