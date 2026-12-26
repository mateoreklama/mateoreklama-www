<?php
// Strona 404: zgaszony kaseton.
function s_pd_404(array $d): string {
    $o = ''; foreach ($d['linki'] as $i => [$t, $h]) $o .= '<a class="' . ($i ? 'lk' : 'b') . '" href="' . $h . '">' . e($t) . ($i ? ' ' . ikona('arrow-right') : '') . '</a>';
    return '<section class="sek e4" aria-labelledby="e4-h"><div class="wew"><div class="e4-k" aria-hidden="true"><p></p></div><h1 id="e4-h">' . e($d['h1']) . '</h1><p class="lead">' . e($d['lead']) . '</p><p class="e4-a">' . $o . '</p></div></section>';
}
