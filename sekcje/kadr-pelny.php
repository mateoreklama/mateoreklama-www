<?php
// Kadr pełny: zdjęcie rośnie z ramki do całego ekranu przy przewijaniu (premium.js, przypięcie), krótkie zdanie na zdjęciu. Bez JS: statyczny pełny kadr.
// Dane: id, foto, alt, tekst (zdanie, <p>, nie nagłówek)
function s_kadr_pelny(array $d): string {
    $id = e($d['id']);
    return '<section class="kad ton-ciemny" id="' . $id . '"><div class="kad__ramka"><div class="kad__img">' . pic($d['foto'], $d['alt'], '100vw') . '</div><p class="kad__t">' . e($d['tekst']) . '</p></div></section>';
}
