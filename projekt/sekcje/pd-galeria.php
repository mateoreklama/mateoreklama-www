<?php
// Galeria realizacji (koncepcja C, 24.12.2026): mur z szyldami, kadry z ulicy, papier, ściana stron, spis wszystkich.
function gal_fig(array $f, string $sizes, bool $eager = false): string {
    $in = '<span class="gal-o">' . pic($f['foto'], $f['alt'], $sizes, '', $eager) . '</span><span class="gal-p"><b>' . e($f['nazwa']) . '</b> <span>' . e($f['opis']) . '</span></span>';
    return '<li class="gal-' . ($f['w'] ?? 'x') . '">' . (empty($f['link']) ? '<div>' . $in . '</div>' : '<a href="' . $f['link'] . '">' . $in . '</a>') . '</li>';
}
function s_pd_galeria(array $d, array $p): string {
    $mur = ''; foreach ($d['mur'] as $i => $f) $mur .= gal_fig($f, ['(max-width: 700px) 46vw, 24vw', '(max-width: 700px) 100vw, 44vw', '(max-width: 700px) 46vw, 34vw'][$i], $i === 1);
    $o = '<section class="gal gal-g" aria-labelledby="gal-h">' . '<div class="gal-c">' . crumbs($p['breadcrumb']) . '</div><h1 id="gal-h">' . e($d['h1']) . '</h1><ul class="gal-mur">' . $mur . '</ul></section>';
    foreach ($d['grupy'] as $i => $g) {
        $l = ''; foreach ($g['lista'] as $f) $l .= gal_fig($f, '(max-width: 700px) 100vw, 55vw');
        $o .= '<section class="gal gal-u" aria-labelledby="gal-u' . $i . '"><div class="gal-n"><h2 id="gal-u' . $i . '">' . e($g['h2']) . '</h2><p>' . e($g['tekst']) . '</p></div><ul class="gal-s">' . $l . '</ul></section>';
    }
    $k = ''; foreach (array_chunk($d['sciana']['zrzuty'], 2) as $para) { $k .= '<div>'; foreach ($para as $n) $k .= pic($n, '', '(max-width: 700px) 45vw, 20rem'); $k .= '</div>'; }
    $o .= '<section class="gal-w" aria-labelledby="gal-w"><div class="gal-n"><h2 id="gal-w">' . e($d['sciana']['h2']) . '</h2><p>' . e($d['sciana']['tekst']) . '</p></div><div class="gal-k" aria-hidden="true">' . $k . '</div></section>';
    $l = ''; foreach ($d['spis'] as [$n, $op, $h]) $l .= '<li><a href="' . $h . '"><b>' . e($n) . '</b> <span>' . e($op) . '</span></a></li>';
    return $o . '<section class="gal gal-l" aria-labelledby="gal-l"><h2 id="gal-l">' . e($d['spis_h2']) . '</h2><ul>' . $l . '</ul></section>';
}
