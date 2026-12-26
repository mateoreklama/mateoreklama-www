<?php
// Opieka na stronie głównej: 4 pakiety jako włączniki na tablicy. Dane z sekcji pd-pakiety (nie dublujemy). Bez JS widać wszystkie cztery.
function s_wl_opieka(array $d): string {
    global $S; $pak = [];
    foreach ($S['strony']['pakiety']['sekcje'] as $s) if ($s['typ'] === 'pd-pakiety') $pak = $s['pakiety'];
    $b = ''; $p = '';
    foreach ($pak as $i => [$n, $cena, $tag, $op, $pkt]) {
        $on = $n === 'Opiekun';
        $li = ''; foreach ($pkt as $x) $li .= '<li>' . e($x) . '</li>';
        $b .= '<button type="button" aria-pressed="' . ($on ? 'true' : 'false') . '" aria-controls="wo-' . $i . '"><i aria-hidden="true"></i><span>' . e($n) . ($on ? '<small>' . e(mb_strtolower($tag)) . '</small>' : '') . '</span></button>';
        $p .= '<li id="wo-' . $i . '"' . ($on ? ' data-on' : '') . '><h3>' . e($n) . '</h3><p class="wo-c"><b class="metka">' . e($cena) . ' zł</b> netto/mies.</p><p>' . e($op) . '</p><ul class="bl-l">' . $li . '</ul></li>';
    }
    return '<section class="sek wo" aria-labelledby="wo-h"><div class="wew wo-g"><div><h2 id="wo-h">' . e($d['h2']) . '</h2><p class="wo-a"><a class="lk" href="/pakiety-obsluga-wordpress/">Porównaj pakiety ' . ikona('arrow-right') . '</a></p>' . (empty($d['tekst']) ? '' : '<p class="wo-o">' . e($d['tekst']) . '</p>') . '<div class="wo-t" role="group" aria-label="Wybierz pakiet" hidden>' . $b . '</div></div><ul class="wo-p">' . $p . '</ul></div></section>';
}
