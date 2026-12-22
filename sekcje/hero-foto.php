<?php
// Hero: zdjęcie na całą szerokość, ciemny gradient od lewej, duży nagłówek, krótki lead, 2 przyciski, pigułka z informacją.
// Dane: foto, alt, h1, lead, akcje[[tekst,href]], pigulka?, kadr? (object-position, np. "70% 50%")
function s_hero_foto(array $d): string {
    $kadr = $d['kadr'] ?? 'srodek';
    return '<section class="hero-foto ton-ciemny" aria-labelledby="hero-t"><div class="hero-foto__img kadr-' . e($kadr) . '">' . pic($d['foto'], $d['alt'], '100vw', '', true) . '</div>'
        . '<div class="container hero-foto__in"><h1 id="hero-t">' . hn($d['h1']) . '</h1><p class="hero-foto__lead">' . e($d['lead']) . '</p>' . akcje($d['akcje'])
        . (!empty($d['pigulka']) ? '<p class="hero-foto__pill">' . e($d['pigulka']) . '</p>' : '') . '</div></section>';
}
