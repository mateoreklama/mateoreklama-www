<?php
function s_wl_realizacje(array $d): string {
    $o = '';
    foreach ($d['lista'] as $i => $r) {
        [$foto, $nazwa, $opis, $h] = $r; $rodzaj = $r[4] ?? '';
        $o .= '<li class="o' . ($i % 4) . (empty($r[5]) ? '' : ' foto') . '"><a href="' . $h . '"><span class="szyba">' . pic($foto, $opis, '(max-width: 700px) 70vw, 24rem') . '</span><span class="pod">' . e($nazwa) . '' . ($rodzaj ? '<small>' . e($rodzaj) . '</small>' : '') . '</span></a></li>';
    }
    return '<section class="re" aria-labelledby="re-h"><div class="re-st"><div class="re-gl"><h2 id="re-h">' . e($d['h2']) . '</h2><p>' . e($d['tekst']) . '</p></div><ul class="re-rzad">' . $o . '</ul><div class="re-pas" aria-hidden="true"><b></b></div><p class="re-w"><a class="re-wa" href="/realizacje/">Wszystkie realizacje ' . ikona('arrow-right') . '</a></p></div></section>';
}
