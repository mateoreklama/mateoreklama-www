<?php
// Hero "próbnik": nagłówek i lead nad rzędem pionowych pasków-zdjęć, które rozwijają się po najechaniu lub fokusie (CSS, bez JS). Każdy pasek linkuje do usługi.
// Dane: h1, lead, akcje[[tekst, href]], paski[{foto, alt, label, tekst, href}] (4-6, pierwszy rozwinięty i ładowany z priorytetem)
function s_hero_paski(array $d): string {
    $o = '<section class="hp ton-jasny" aria-labelledby="hero-t"><div class="container"><div class="hp__top"><h1 id="hero-t">' . hn($d['h1']) . '</h1><div class="hp__side"><p class="hp__lead">' . e($d['lead']) . '</p>' . akcje($d['akcje']) . '</div></div>';
    $o .= '<ul class="hp__row" role="list">';
    foreach ($d['paski'] as $i => $s) {
        $o .= '<li class="hp__strip' . ($i === 0 ? ' hp__strip--def' : '') . '"><a href="' . e($s['href']) . '"><span class="hp__img">' . pic($s['foto'], $s['alt'], '(min-width: 900px) 640px, 100vw', '', $i === 0) . '</span>'
            . '<span class="hp__cap"><span class="hp__label">' . e($s['label']) . '</span><span class="hp__txt">' . e($s['tekst']) . '</span></span></a></li>';
    }
    return $o . '</ul></div></section>';
}
