<?php
function s_wl_realizacje(array $d): string {
    $o = '';
    foreach ($d['lista'] as $i => [$foto, $nazwa, $opis, $h]) {
        $o .= '<li class="o' . ($i % 4) . ($foto === 'taniej-auto-bok' ? ' foto' : '') . '"><a href="' . $h . '"><span class="szyba">' . pic($foto, $opis, '(max-width: 700px) 70vw, 24rem') . '</span><span class="pod">' . e($nazwa) . '</span></a></li>';
    }
    return '<section class="re" aria-labelledby="re-h"><div class="re-st"><div class="re-gl"><h2 id="re-h">' . e($d['h2']) . '</h2><p>' . e($d['tekst']) . ' <a href="/realizacje/">Wszystkie realizacje</a></p></div><ul class="re-rzad">' . $o . '</ul><div class="re-pas" aria-hidden="true"><b></b></div></div></section>';
}
