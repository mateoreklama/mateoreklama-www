<?php
function wl_warstwa(string $n, string $cls, string $alt): string {
    global $IMG; $m = $IMG[$n];
    $set = implode(', ', array_map(fn($w) => "/assets/img/$n-$w.webp {$w}w", $m['ws']));
    return '<img' . ($cls ? ' class="' . $cls . '" fetchpriority="low"' : ' fetchpriority="high"') . ' src="/assets/img/' . $n . '-' . max($m['ws']) . '.webp" srcset="' . $set . '" sizes="(max-width: 960px) 165vw, 124vw" width="1600" height="1066" alt="' . e($alt) . '" decoding="async">';
}
function wl_sprzet(string $n, string $cls, string $sizes, string $alt): string {
    global $IMG; $m = $IMG[$n];
    $set = implode(', ', array_map(fn($w) => "/assets/img/$n-$w.webp {$w}w", $m['ws']));
    // Bez src: zdjęcia sprzętu wczytuje main.js (po load i tuż przed pokazaniem).
    return '<img src="data:image/gif;base64,R0lGODlhAQABAAAAACw=" data-srcset="' . $set . '" sizes="' . $sizes . '" width="' . $m['w'] . '" height="' . $m['h'] . '" alt="' . e($alt) . '"' . ($cls ? ' class="' . $cls . '"' : '') . ' decoding="async">';
}
function s_wl_hero(array $d): string {
    $p = 'M403 437L915 475 920 760 403 743Z';
    $sp = '';
    foreach ($d['strony'] as [$desk, $mob, $adres, $podpis, $href]) {
        $sp .= '<div class="sp-k" inert><div class="okno"><div class="okno-b" aria-hidden="true"><i></i><i></i><i></i><span>' . e($adres) . '</span></div>' . wl_sprzet($desk, '', '(max-width: 960px) 84vw, 42vw', "Strona $adres na komputerze") . '</div>'
            . '<div class="tel">' . wl_sprzet($mob, '', '(max-width: 960px) 22vw, 11vw', "Strona $adres na telefonie") . '</div>'
            . '<p class="sp-p"><a class="sp-l" href="' . $href . '">' . e($podpis) . ' ' . ikona('arrow-right') . '</a></p></div>';
    }
    return '<section class="hero" id="hero" data-s="szyld" aria-labelledby="hero-h"><div class="noc">' . wl_warstwa('k-noc', '', 'Kaseton reklamowy na ścianie kamienicy nocą')
    . '<img class="tlo" src="data:image/gif;base64,R0lGODlhAQABAAAAACw=" data-src="/assets/img/k-noc-tlo-480.webp" width="480" height="320" alt="" decoding="async">' . wl_warstwa('k-swiatlo', 'sw', '')
    . '<svg class="pan sw" viewBox="0 0 1600 1066" aria-hidden="true"><defs><radialGradient id="g" cx=".5" cy=".5" r=".75"><stop offset="0" class="g1"/><stop offset=".55" class="g2"/><stop offset="1" class="g3"/></radialGradient><filter id="bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="38"/></filter></defs>'
    . '<path d="' . $p . '" class="luna" filter="url(#bl)"/><path d="' . $p . '" fill="url(#g)"/><g class="napis" transform="matrix(1 .054 0 1 403 437)" text-anchor="middle"><text class="n1" x="257" y="178">WIDAĆ</text><text class="n2" x="257" y="240">Twoją firmę</text></g></svg>'
    . '</div><div class="cie"></div>'
    . '<div class="tx"><h1 id="hero-h">' . e($d['h1']) . '</h1><p>' . e($d['lead']) . '</p><div class="r"><a class="b" href="#kontakt">Wyceń projekt</a>'
    . '<div class="px"><div class="px-s" role="group" aria-label="Co pokazać"><button type="button" data-p="szyld" aria-pressed="true">Na ulicy</button><button type="button" data-p="www" aria-pressed="false">W internecie</button></div>'
    . '<button class="px-z" type="button" aria-label="Zatrzymaj zmianę">' . ikona('pause', 'ik i-pauza', 'fill') . ikona('play', 'ik i-graj', 'fill') . '</button></div></div></div>'
    . '<div class="sp"><div class="lu" aria-hidden="true"><i></i><i></i><b></b></div>' . $sp . '</div></section>';
}
