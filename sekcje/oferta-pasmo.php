<?php
// Pasmo oferty: poziomy pas kart ze zdjęciem. Przewijanie: palcem (natywnie), myszką przez przeciąganie (main.js), strzałkami pod nagłówkiem (tylko z JS i myszką), klawiaturą. Każda karta linkuje do usługi. Usługi z $S['uslugi'].
// Dane: id, ton, h2, lead, link[tekst, href]
function op_strzalka(bool $lewo): string {
    return '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="' . ($lewo ? 'M15 5l-7 7 7 7' : 'M9 5l7 7-7 7') . '"/></svg>';
}
function s_oferta_pasmo(array $d): string {
    global $S;
    $id = e($d['id']);
    $o = '<section class="op sekcja ' . e($d['ton'] ?? 'ton-ciemny') . '" id="' . $id . '" aria-labelledby="' . $id . '-t"><div class="container op__head"><div><h2 id="' . $id . '-t">' . hn($d['h2']) . '</h2><p>' . e($d['lead']) . '</p></div><div class="op__side"><a class="strzalka" href="' . e($d['link'][1]) . '">' . e($d['link'][0]) . '</a>'
        . '<span class="op__nav"><button type="button" class="op__btn" data-op="-1" aria-controls="' . $id . '-lista" aria-label="Poprzednie usługi">' . op_strzalka(true) . '</button><button type="button" class="op__btn" data-op="1" aria-controls="' . $id . '-lista" aria-label="Następne usługi">' . op_strzalka(false) . '</button></span></div></div>';
    $o .= '<ul class="op__track" id="' . $id . '-lista" role="list" tabindex="0" aria-label="' . hn($d['h2']) . ', przewijana lista">';
    foreach ($S['uslugi'] as $u) {
        $o .= '<li><a class="op__card" href="' . e($u['slug']) . '"><span class="op__img">' . pic($u['foto'], $u['alt'], '(min-width: 900px) 360px, 80vw') . '</span><span class="op__cap"><span class="op__t">' . e($u['nazwa']) . '</span><span class="op__d">' . e($u['krotko']) . '</span></span></a></li>';
    }
    return $o . '</ul></section>';
}
