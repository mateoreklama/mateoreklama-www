<?php
// Realizacje w mozaice kafli o różnej wielkości z filtrem po usłudze (bez JS widać wszystkie kafle, filtr jest ukryty).
// Dane: id, ton, h2, lead, realizacje[{id, h2, miejsce, tekst, zakres[], foto, alt, usluga}]
function s_realizacje_mozaika(array $d): string {
    $id = e($d['id']);
    $us = [];
    foreach ($d['realizacje'] as $r) { $u = bento_usluga($r['usluga']); $us[$u['id']] = $u['nazwa']; }
    $o = '<section class="rm sekcja ' . e($d['ton'] ?? 'ton-jasny') . '" id="' . $id . '" aria-labelledby="' . $id . '-t"><div class="container"><div class="rm__head"><h2 id="' . $id . '-t">' . hn($d['h2']) . '</h2><p>' . e($d['lead']) . '</p></div>'
       . '<div class="rm__filters" role="group" aria-label="Filtr realizacji według usługi"><button type="button" class="rm__f" data-f="all" aria-pressed="true">Wszystkie</button>';
    foreach ($us as $slug => $n) { $o .= '<button type="button" class="rm__f" data-f="' . e($slug) . '" aria-pressed="false">' . e($n) . '</button>'; }
    $o .= '</div><ul class="rm__grid" role="list">';
    foreach ($d['realizacje'] as $i => $r) {
        $u = bento_usluga($r['usluga']);
        $o .= '<li class="rm__tile rm__tile--n' . $i . '" data-u="' . e($u['id']) . '"><a href="' . e($u['slug']) . '">' . pic($r['foto'], $r['alt'], '(min-width: 900px) 760px, 100vw')
            . '<div class="rm__cap"><h3>' . e($r['h2']) . '</h3><p class="rm__meta">' . e($r['miejsce']) . '</p><p class="rm__tags">' . e(implode(', ', $r['zakres'])) . '</p></div></a></li>';
    }
    return $o . '</ul></div></section>';
}
