<?php
// Hero-plakat: zdjęcie na całą szerokość, gigantyczny znak firmy ucięty u dołu (litery wjeżdżają po kolei, CSS), mały opis w H1, krótki tekst z przyciskiem.
// Dane: foto, alt, znak, opis (zostaje w H1), meta?, lead, akcje[[tekst,href]], kadr? (object-position)
function s_hero_plakat(array $d): string {
    $lit = '';
    foreach (mb_str_split($d['znak']) as $i => $ch) { $lit .= '<span class="hpl__l hpl__l--' . ($i + 1) . '">' . e($ch) . '</span>'; }
    return '<section class="hpl ton-ciemny" aria-labelledby="hpl-t"><div class="hpl__img">' . pic($d['foto'], $d['alt'], '100vw', '', true) . '</div>'
        . (!empty($d['meta']) ? '<p class="hpl__meta">' . e($d['meta']) . '</p>' : '')
        . '<h1 id="hpl-t"><span class="hpl__znak"><span class="sr-only">' . e($d['znak']) . '</span><span aria-hidden="true">' . $lit . '</span></span> <small class="hpl__opis">' . e($d['opis']) . '</small></h1>'
        . '<div class="hpl__side"><p>' . e($d['lead']) . '</p>' . akcje($d['akcje']) . '</div></section>';
}
