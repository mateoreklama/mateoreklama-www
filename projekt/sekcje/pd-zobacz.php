<?php
// „Zobacz też”: 2 pasujące usługi na dole strony usługi.
function s_pd_zobacz(array $d): string {
    global $S; $o = '';
    foreach ($d['uslugi'] as $id) foreach ($S['uslugi'] as $x) if ($x['id'] === $id) $o .= '<li><a href="' . $x['slug'] . '"><span class="kolo">' . ikona($x['ikona']) . '</span><span><b>' . e($x['menu']) . '</b>' . e($x['opis']) . '</span>' . ikona('arrow-right') . '</a></li>';
    return '<section class="sek zt" aria-labelledby="zt-h"><div class="wew"><h2 id="zt-h">Zobacz też</h2><ul>' . $o . '</ul></div></section>';
}
