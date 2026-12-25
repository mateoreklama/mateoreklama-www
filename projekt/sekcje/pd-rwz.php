<?php
// Trzy propozycje listy realizacji (25.12.2026): 1 billboard obrotowy, 2 odklejana folia, 3 stół. Bez JS i przy ograniczonym ruchu: siatka.
function rwz_url(string $n): string { global $IMG; return '/assets/img/' . $n . '-' . max($IMG[$n]['ws']) . '.webp'; }
function s_pd_rwz(array $d, array $p): string {
    global $S; $w = $d['wariant']; $l = '';
    foreach ($S['strony']['realizacje']['sekcje'][0]['lista'] as $f) {
        $k = substr($f['foto'], 2);
        if ($w === 2 && !in_array($k, $d['wybor'], true)) continue;
        $sz = null; foreach (["g-$k", "r-$k-d", "r-$k-f1"] as $n) if (isset($GLOBALS['IMG'][$n])) { $sz = $n; break; }
        if ($k === 'rajskie-com-pl') $sz = 'g-rajskie-www'; if ($k === 'drirenakopec-pl') $sz = 'g-kopec-www';
        $in = pic($f['foto'], $f['alt'], '(max-width: 50rem) 60vw, 24rem') . '<span class="rw-p"><b>' . e($f['nazwa']) . '</b> <span>' . e($f['opis']) . '</span></span>';
        $l .= '<li data-kolor="' . $f['kolor'] . '" data-grupa="' . $f['grupa'] . '" data-szer="' . rwz_url($sz) . '" data-pion="' . rwz_url($f['foto']) . '">' . (empty($f['link']) ? '<div class="rw-k">' . $in . '</div>' : '<a class="rw-k" href="' . $f['link'] . '">' . $in . '</a>') . '</li>';
    }
    $n = ''; foreach ([1 => 'Billboard', 2 => 'Folia', 3 => 'Stół'] as $i => $t) $n .= '<a href="/propozycja-' . $i . '/"' . ($i === $w ? ' aria-current="page"' : '') . '>' . $i . '. ' . $t . '</a>';
    return '<section class="rw rw' . $w . '" data-w="' . $w . '" aria-labelledby="rw-h"><div class="rw-s"><div class="rw-t"><h1 id="rw-h">Realizacje</h1><p>' . e($d['lead']) . '</p></div><ul class="rw-l">' . $l . '</ul></div></section>'
        . '<nav class="rw-n" aria-label="Propozycje">' . $n . '</nav>';
}
