<?php
// Duże rzędy usług (Oferta): każdy rząd to link, zapala się po najechaniu i przy przewijaniu.
function s_pd_rzedy(array $d): string {
    $o = ''; foreach ($d['lista'] as [$ik, $t, $op, $h]) $o .= '<li><a href="' . $h . '"><span class="kolo">' . ikona($ik) . '</span><h3>' . e($t) . '</h3><p>' . e($op) . '</p>' . ikona('arrow-right', 'ik rz-s') . '</a></li>';
    return '<section class="sek rz" aria-labelledby="rz-h"><div class="wew"><h2 id="rz-h">' . e($d['h2']) . '</h2><ul>' . $o . '</ul></div></section>';
}
