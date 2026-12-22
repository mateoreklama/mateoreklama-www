<?php
// Nagłówek podstrony: okruszki, H1, lead, opcjonalnie pigułki-kotwice, telefon i zdjęcie po prawej.
// Dane: ton, foto?, alt?, kotwice?[[tekst, href]], telefon?(bool)   (h1/lead/breadcrumb ze strony)
function s_naglowek_pod(array $d, array $p): string {
    $o = '<section class="np ' . e($d['ton'] ?? 'ton-ciemny') . '"><div class="container np__grid"><div>' . crumbs($p['breadcrumb']) . '<h1>' . e($p['h1']) . '</h1><p class="np__lead">' . e($p['lead']) . '</p>';
    if (!empty($d['kotwice'])) { $o .= '<ul class="np__chips" role="list">'; foreach ($d['kotwice'] as [$t, $h]) { $o .= '<li><a href="' . e($h) . '">' . e($t) . '</a></li>'; } $o .= '</ul>'; }
    if (!empty($d['telefon'])) { $o .= tel_link('tel np__tel'); }
    $o .= '</div>' . (!empty($d['foto']) ? '<div class="np__foto">' . pic($d['foto'], $d['alt'], '(min-width: 900px) 760px, 100vw', '', true) . '</div>' : '') . '</div></section>';
    return $o;
}
