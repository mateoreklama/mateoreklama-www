<?php
function s_wl_kroki(array $d): string {
    $o = ''; foreach ($d['lista'] as [$ik, $t, $op]) { $o .= '<li><span class="kolo">' . ikona($ik) . '</span><h3>' . e($t) . '</h3><p>' . e($op) . '</p></li>'; }
    return '<section class="sek kr-s" aria-labelledby="kr-h"><div class="wew"><h2 id="kr-h">' . e($d['h2']) . '</h2><ul class="kroki">' . $o . '</ul>' . (empty($d['dopisek']) ? '' : '<p class="lead">' . e($d['dopisek']) . '</p>') . '</div></section>';
}
