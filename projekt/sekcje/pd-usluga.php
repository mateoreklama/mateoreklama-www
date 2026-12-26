<?php
// Oferta: pasek skrótów i 6 dużych sekcji usług, każda z innym układem i elementem graficznym.
function s_pd_usluga(array $d): string {
    $nav = ''; $out = '';
    foreach ($d['lista'] as $x) {
        $id = $x['id']; $nav .= '<li><a href="#' . $id . '">' . e($x['skrot']) . '</a></li>';
        $li = ''; foreach ($x['konkrety'] as $k) $li .= '<li>' . e($k) . '</li>';
        $lk = ''; foreach ($x['linki'] as $i => [$t, $h]) $lk .= '<a class="' . ($i ? 'lk' : 'b') . '" href="' . $h . '">' . e($t) . ($i ? ' ' . ikona('arrow-right') : '') . '</a>';
        $v = $x['typ'];
        $sz = '(max-width: 960px) 100vw, 45vw';
        if ($v === 'okno') $f = '<figure class="uf uf-okno"><i aria-hidden="true"></i>' . pic($x['foto'][0], $x['alt'][0], $sz) . '</figure>';
        elseif ($v === 'telefon') $f = '<figure class="uf uf-tel">' . pic($x['foto'][0], $x['alt'][0], '18rem') . '</figure>';
        elseif ($v === 'biurko') $f = '<figure class="uf uf-biurko">' . pic($x['foto'][0], $x['alt'][0], '(max-width: 960px) 80vw, 34vw') . pic($x['foto'][1], $x['alt'][1], '(max-width: 960px) 60vw, 24vw') . '</figure>';
        elseif ($v === 'pelne') $f = '<figure class="uf uf-pelne">' . pic($x['foto'][0], $x['alt'][0], '100vw') . '</figure>';
        elseif ($v === 'druk') $f = '<figure class="uf uf-ark">' . pic($x['foto'][0], $x['alt'][0], '(max-width: 960px) 80vw, 24rem') . '<p aria-hidden="true"><i></i><i></i><i></i><i></i></p></figure>';
        else { $s = ''; foreach ($x['pakiety'] as $i => $n) $s .= '<li class="uj-' . $i . '"><span>' . e($n) . '</span><i></i></li>'; $f = '<div class="uf uf-tab" aria-hidden="true"><ul>' . $s . '</ul></div>'; }
        $out .= '<section class="sek us us--' . $v . (empty($x['jasna']) ? '' : ' jasna') . '" id="' . $id . '" aria-labelledby="' . $id . '-h"><div class="wew us-g"><div class="us-t"><h2 id="' . $id . '-h">' . e($x['h2']) . '</h2><p class="lead">' . e($x['tekst']) . '</p><ul class="us-k">' . $li . '</ul><p class="us-a">' . $lk . '</p></div>' . $f . '</div></section>';
    }
    return '<nav class="uj jasna" aria-label="Usługi na tej stronie"><ul>' . $nav . '</ul></nav>' . $out;
}
