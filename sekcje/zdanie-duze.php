<?php
// Duże zdanie: H2 w skali plakatu, słowa rozjaśniają się przy przewijaniu (CSS scroll-driven, bez JS), pod spodem akapit i przyciski.
// Dane: id, ton, tekst (H2), tekst2, akcje
function s_zdanie_duze(array $d): string {
    $id = e($d['id']);
    return '<section class="zd sekcja ' . e($d['ton'] ?? 'ton-jasny') . '" id="' . $id . '" aria-labelledby="' . $id . '-t"><div class="container zd__grid"><h2 id="' . $id . '-t" class="zd__h">' . slowa($d['tekst']) . '</h2><div class="zd__rest"><p>' . e($d['tekst2']) . '</p>' . akcje($d['akcje']) . '</div></div></section>';
}
