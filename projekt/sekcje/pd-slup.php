<?php
// Słup ogłoszeniowy: spirala plakatów 3D kręcona przewijaniem (pd-slup.js). Bez JS i przy reduced motion: zwykła siatka plakatów.
function slup_tusz(string $hex): string { // ciemny albo jasny tekst, zależnie od kontrastu z tłem
    $l = 0; foreach ([[1, .2126], [3, .7152], [5, .0722]] as [$o, $w]) { $c = hexdec(substr($hex, $o, 2)) / 255; $l += $w * ($c <= .03928 ? $c / 12.92 : (($c + .055) / 1.055) ** 2.4); }
    return ($l + .05) / .055 > 1.03 / ($l + .05) ? 'c' : 'j';
}
function s_pd_slup(array $d, array $p): string {
    $l = '';
    foreach ($d['lista'] as $i => $f) {
        $in = pic($f['foto'], $f['alt'], '(max-width: 50rem) 62vw, 26rem', '', $i === 0) . '<span class="sl-p"><b>' . e($f['nazwa']) . '</b> <span>' . e($f['opis']) . '</span></span>';
        $l .= '<li class="sl" data-kolor="' . $f['kolor'] . '" data-tusz="' . slup_tusz($f['kolor']) . '" data-grupa="' . $f['grupa'] . '">' . (empty($f['link']) ? '<div class="sl-k">' . $in . '</div>' : '<a class="sl-k" href="' . $f['link'] . '">' . $in . '</a>') . '</li>';
    }
    $g = ''; foreach ($d['grupy'] as [$k, $n]) $g .= '<button type="button" data-do="' . $k . '">' . e($n) . '</button>';
    return '<section class="slup" aria-labelledby="slup-h"><div class="slup-s"><div class="slup-t">' . crumbs($p['breadcrumb']) . '<h1 id="slup-h">' . e($d['h1']) . '</h1><p>' . e($d['lead']) . '</p></div>'
        . '<div class="slup-3"><ul>' . $l . '</ul></div>'
        . '<div class="slup-g" hidden role="group" aria-label="Przejdź do rodzaju prac">' . $g . '</div>'
        . '<div class="slup-o" hidden><div class="slup-n" aria-hidden="true"><b></b><span></span></div><div class="slup-b"><button type="button" data-krok="-1" aria-label="Poprzedni projekt">' . ikona('arrow-right') . '</button><button type="button" data-krok="1" aria-label="Następny projekt">' . ikona('arrow-right') . '</button><a href="/realizacje/">Zobacz projekt</a></div></div></div></section>';
}
