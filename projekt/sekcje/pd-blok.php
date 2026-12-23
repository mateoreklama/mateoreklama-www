<?php
// Blok treści. uklad: bok (nagłówek z lewej, treść z prawej) | kolumny (karty z listami) | numery (lista numerowana w 2 kolumnach)
function s_pd_blok(array $d): string {
    static $n = 0; $id = 'bl-' . (++$n);
    $u = $d['uklad'] ?? 'bok';
    $t = ''; foreach ($d['akapity'] ?? [] as $a) $t .= '<p>' . e($a) . '</p>';
    $l = ''; if (!empty($d['lista'])) { foreach ($d['lista'] as $x) $l .= '<li>' . e($x) . '</li>'; $l = '<ul class="bl-l' . ($u === 'numery' ? ' bl-l--n' : '') . '">' . $l . '</ul>'; }
    $k = '';
    foreach ($d['karty'] ?? [] as $c) {
        $li = ''; foreach ($c[2] ?? [] as $x) $li .= '<li>' . e($x) . '</li>';
        $k .= '<li class="bl-k"><span class="kolo">' . ikona($c[0]) . '</span><h3>' . e($c[1]) . '</h3>' . (empty($c[3]) ? '' : '<p>' . e($c[3]) . '</p>') . ($li ? '<ul class="bl-l">' . $li . '</ul>' : '') . (empty($c[4]) ? '' : '<a class="lk" href="' . $c[4][1] . '">' . e($c[4][0]) . ' ' . ikona('arrow-right') . '</a>') . '</li>';
    }
    if ($k) $k = '<ul class="bl-ks">' . $k . '</ul>';
    $lk = empty($d['link']) ? '' : '<a class="lk" href="' . $d['link'][1] . '">' . e($d['link'][0]) . ' ' . ikona('arrow-right') . '</a>';
    return '<section class="sek bl bl--' . $u . (empty($d['ton']) ? '' : ' bl--' . $d['ton']) . '" aria-labelledby="' . $id . '"><div class="wew bl-g"><h2 id="' . $id . '">' . e($d['h2']) . '</h2><div class="bl-t">' . $t . $l . $k . $lk . '</div></div></section>';
}
