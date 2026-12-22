<?php
function s_wl_opinie(array $d): string {
    $o = '';
    foreach ($d['lista'] as [$c, $kto]) {
        $o .= '<figure><div><div class="gw" role="img" aria-label="5 na 5 gwiazdek">' . str_repeat(ikona('star', 'ik', 'fill'), 5) . '</div><blockquote>' . e($c) . '</blockquote><p class="kto">' . e($kto) . ', opinia z Google</p></div></figure>';
    }
    return '<section class="op" aria-labelledby="op-h"><div class="szy"></div><div class="tab"><div class="li"><h2 id="op-h">' . e($d['h2']) . '</h2><p>' . e($d['tekst']) . '</p><a class="lk" href="https://www.google.com/maps/place/?q=place_id:ChIJ_96uB541GkcRp7WLrNUOYnU">Przeczytaj wszystkie ' . ikona('arrow-right') . '</a></div>' . $o . '</div></section>';
}
