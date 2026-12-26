<?php
// Cennik: grupy kart "nazwa, cena netto, brutto, opis, punkty".
function s_pd_ceny(array $d): string {
    static $n = 0; $id = 'ce-' . (++$n); $o = '';
    foreach ($d['karty'] as [$t, $netto, $brutto, $op, $pkt]) {
        $li = ''; foreach ($pkt as $x) $li .= '<li>' . e($x) . '</li>';
        $o .= '<li><h3>' . e($t) . '</h3><p class="ce-c"><b class="metka">' . e($netto) . '</b><span>' . e($brutto) . '</span></p><p>' . e($op) . '</p><ul class="bl-l">' . $li . '</ul></li>';
    }
    return '<section class="sek ce' . (empty($d['ton']) ? '' : ' bl--' . $d['ton']) . '"' . (empty($d['id']) ? '' : ' id="' . $d['id'] . '"') . ' aria-labelledby="' . $id . '"><div class="wew"><h2 id="' . $id . '">' . e($d['h2']) . '</h2><ul class="ce-s">' . $o . '</ul></div></section>';
}
