<?php
// Przykłady stron HTML: wzory z odprojektudorealizacji.pl (firmy fikcyjne) i prawdziwa realizacja.
function s_pd_wzory(array $d): string {
    $o = ''; foreach ($d['lista'] as [$foto, $alt, $t, $op, $h]) $o .= '<li><a href="' . $h . '">' . pic($foto, $alt, '(max-width: 640px) 100vw, (max-width: 1100px) 50vw, 22vw') . '<h3>' . e($t) . '</h3><p>' . e($op) . '</p></a></li>';
    return '<section class="sek wz jasna" aria-labelledby="wz-h"><div class="wew"><h2 id="wz-h">' . e($d['h2']) . '</h2><ul>' . $o . '</ul></div></section>';
}
