<?php
// Nagłówek podstrony usługi, wariant B: zdjęcie na całą szerokość pod ciemną osłoną, H1 w skali plakatu po lewej, rożek jak w przyciskach.
// Dane: ton?, foto, alt, akcje[[tekst, href]]   (h1/lead/breadcrumb ze strony)
function s_usluga_plakat(array $d, array $p): string {
    $o = '<section class="up ' . e($d['ton'] ?? 'ton-ciemny') . '"><div class="up__bg">' . pic($d['foto'], $d['alt'], '100vw', '', true) . '</div>'
       . '<div class="container up__txt">' . crumbs($p['breadcrumb']) . '<h1>' . e($p['h1']) . '</h1><p class="up__lead">' . e($p['lead']) . '</p><p class="akcje">';
    foreach ($d['akcje'] as $i => [$t, $h]) { $o .= '<a class="btn' . ($i ? ' btn--obrys' : '') . '" href="' . e($h) . '">' . (str_starts_with($h, 'tel:') ? nowrap($t) : e($t)) . '</a> '; }
    return $o . '</p></div></section>';
}
