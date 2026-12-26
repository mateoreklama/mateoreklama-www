<?php
function s_wl_kontakt(array $d): string {
    global $S; $f = $S['firma'];
    return '<section class="sek ko" id="kontakt" aria-labelledby="ko-h"><div class="wew ko-g"><h2 id="ko-h">' . e($d['h2']) . '</h2><div><p class="lead">' . e($d['tekst']) . '</p><p class="ko-a"><a class="b" href="' . ($d['przycisk'][1] ?? '/kontakt/') . '">' . e($d['przycisk'][0] ?? 'Wyceń projekt') . '</a>' . (empty($d['link']) ? '' : '<a class="lk" href="' . $d['link'][1] . '">' . e($d['link'][0]) . ' ' . ikona('arrow-right') . '</a>') . '</p><p><a href="mailto:' . $f['email'] . '">' . e($f['email']) . '</a></p></div></div></section>';
}
