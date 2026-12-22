<?php
// Zasady w czterech kolumnach pod szerokim zdjęciem; każda kolumna zaczyna się kolorowym znacznikiem (jak próbka farby), bez numeracji.
// Dane: id, ton, h2, foto, alt, zasady[[tytul, opis]] (4)
function s_zasady_slupy(array $d): string {
    $id = e($d['id']);
    $o = '<section class="zs sekcja ' . e($d['ton'] ?? 'ton-jasny') . '" id="' . $id . '" aria-labelledby="' . $id . '-t"><div class="container"><div class="zs__foto">' . pic($d['foto'], $d['alt'], '(min-width: 900px) 1200px, 100vw') . '<h2 id="' . $id . '-t">' . hn($d['h2']) . '</h2></div><ul class="zs__cols" role="list">';
    foreach ($d['zasady'] as $z) { [$t, $o2] = $z; $o .= '<li>' . ik($z[2] ?? null, 'ik ik--lista') . '<h3>' . e($t) . '</h3><p>' . e($o2) . '</p></li>'; }
    return $o . '</ul></div></section>';
}
