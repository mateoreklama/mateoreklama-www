<?php
function s_pd_portfolio(array $d): string {
    $o = '';
    foreach ($d['lista'] as $i => [$foto, $nazwa, $opis, $h, $kat]) $o .= '<li><a href="' . $h . '">' . pic($foto, $opis, '(max-width: 700px) 100vw, (max-width: 1100px) 50vw, 20rem', '', !empty($d['pierwsza']) && $i < 1) . '<span class="po-k">' . e($kat) . '</span><h3>' . e($nazwa) . '</h3></a></li>';
    static $n = 0; $id = 'po-' . (++$n);
    return '<section class="sek po" aria-labelledby="' . $id . '"><div class="wew"><h2 id="' . $id . '">' . e($d['h2']) . '</h2><ul class="po-s">' . $o . '</ul></div></section>';
}
