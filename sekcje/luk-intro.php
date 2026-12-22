<?php
// Arkusz z zaokrągloną górą nachodzący na hero; duży tekst z ruchem słów + zdjęcie w łuku.
// Dane: id, h2, tekst (duży, słowo po słowie), tekst2, foto, alt, akcje?
function s_luk_intro(array $d): string {
    return '<section class="luk ton-jasny" id="' . e($d['id']) . '" aria-labelledby="' . e($d['id']) . '-t"><div class="container luk__grid">'
        . '<div class="luk__txt"><h2 class="luk__big" id="' . e($d['id']) . '-t">' . slowa($d['tekst']) . '</h2><p class="luk__more">' . e($d['tekst2']) . '</p>'
        . (!empty($d['akcje']) ? akcje($d['akcje']) : '') . '</div>'
        . '<div class="luk__foto">' . pic($d['foto'], $d['alt'], '(min-width: 900px) 880px, 170vw') . '</div></div></section>';
}
