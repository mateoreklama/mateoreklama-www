<?php
function s_wl_kroki(array $d): string {
    $o = ''; foreach ($d['lista'] as $k) { [$ik, $t, $op] = $k; $o .= '<li><span class="kolo">' . ikona($ik) . '</span><h3>' . e($t) . '</h3><p>' . e($op) . (empty($k[3]) ? '' : '<a class="lk kr-l" href="' . $k[3][1] . '">' . e($k[3][0]) . ' ' . ikona('arrow-right') . '</a>') . '</p></li>'; }
    return '<section class="sek kr-s" aria-labelledby="kr-h"><div class="wew"><h2 id="kr-h">' . e($d['h2']) . '</h2><ul class="kroki">' . $o . '</ul>' . (empty($d['dopisek']) ? '' : '<p class="lead">' . e($d['dopisek']) . '</p>') . '</div></section>';
}
