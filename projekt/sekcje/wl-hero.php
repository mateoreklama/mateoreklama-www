<?php
function wl_warstwa(string $n, string $cls, string $alt): string {
    global $IMG; $m = $IMG[$n];
    $set = implode(', ', array_map(fn($w) => "/assets/img/$n-$w.webp {$w}w", $m['ws']));
    return '<img' . ($cls ? ' class="' . $cls . '" fetchpriority="low"' : ' fetchpriority="high"') . ' src="/assets/img/' . $n . '-' . max($m['ws']) . '.webp" srcset="' . $set . '" sizes="(max-width: 960px) 165vw, 124vw" width="1600" height="1066" alt="' . e($alt) . '" decoding="async">';
}
function s_wl_hero(array $d): string {
    $p = 'M403 437L915 475 920 760 403 743Z';
    return '<section class="hero" id="hero" data-s="szyld" aria-labelledby="hero-h"><div class="noc">' . wl_warstwa('k-noc', '', 'Kaseton reklamowy na ścianie kamienicy nocą') . wl_warstwa('k-swiatlo', 'sw', '')
    . '<svg class="pan sw" viewBox="0 0 1600 1066" aria-hidden="true"><defs><radialGradient id="g" cx=".5" cy=".5" r=".75"><stop offset="0" class="g1"/><stop offset=".55" class="g2"/><stop offset="1" class="g3"/></radialGradient><filter id="bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="38"/></filter></defs>'
    . '<path d="' . $p . '" class="luna" filter="url(#bl)"/><path d="' . $p . '" fill="url(#g)"/><g class="napis" transform="matrix(1 .054 0 1 403 437)" text-anchor="middle"><text class="n1" x="257" y="178">WIDAĆ</text><text class="n2" x="257" y="240">Twoją firmę</text></g></svg>'
    . wl_warstwa('k-swiatlo-www', 'ww', '')
    . '<svg class="pan ww" viewBox="0 0 1600 1066" aria-hidden="true"><path d="' . $p . '" class="luna2" filter="url(#bl)"/><clipPath id="cp"><path d="' . $p . '"/></clipPath><g clip-path="url(#cp)"><path class="bialy" d="M403 437h520v330H403z"/><g transform="matrix(1 .062 0 1 403 437)"><image href="/assets/img/pole-kadr-800.webp" x="0" y="24" width="520" height="305"/><path class="listwa" d="M0 0h520v24H0z"/><g class="kropki"><circle cx="14" cy="12" r="4.5"/><circle cx="29" cy="12" r="4.5"/><circle cx="44" cy="12" r="4.5"/></g><path class="bialy" d="M64 5h330v14H64z"/></g></g></svg></div><div class="cie"></div>'
    . '<div class="tx"><h1 id="hero-h">' . e($d['h1']) . '</h1><p>' . e($d['lead']) . '</p><div class="r"><a class="b" href="#kontakt">Wyceń projekt</a><button class="wl" type="button" role="switch" aria-checked="true" id="wl" aria-label="Światło na szyldzie"><i aria-hidden="true"></i><span aria-hidden="true">Zgaś szyld</span></button></div></div></section>';
}
