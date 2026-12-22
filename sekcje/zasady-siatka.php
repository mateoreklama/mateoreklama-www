<?php
// Zasady pracy: wysokie zdjęcie po lewej, nagłówek i siatka 2x2 numerowanych zasad po prawej.
// Dane: id, ton, h2, foto, alt, zasady[[tytul, opis]]
function s_zasady_siatka(array $d): string {
    $id = e($d['id']);
    $o = '<section class="zs sekcja ' . e($d['ton'] ?? 'ton-ciemny') . '" id="' . $id . '" aria-labelledby="' . $id . '-t"><div class="container zs__grid"><div class="zs__foto">' . pic($d['foto'], $d['alt'], '(min-width: 900px) 520px, 100vw') . '</div>'
       . '<div class="zs__body"><h2 id="' . $id . '-t">' . hn($d['h2']) . '</h2><ol class="zs__list">';
    foreach ($d['zasady'] as $i => $z) { [$t, $op] = $z; $o .= '<li>' . (!empty($z[2]) ? ik($z[2], 'ik ik--lista') : '<span class="zs__n" aria-hidden="true">' . nn($i) . '</span>') . '<h3>' . e($t) . '</h3><p>' . e($op) . '</p></li>'; }
    return $o . '</ol></div></div></section>';
}
