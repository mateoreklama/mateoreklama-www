<?php
// Kroki w poziomie z dużymi numerami i linią rysowaną przy przewijaniu; obok zdjęcie.
// Dane: id, ton, h2, kroki[[tytul, opis]], foto?, alt?
function s_kroki_linia(array $d): string {
    $id = e($d['id']);
    $o = '<section class="kl sekcja ' . e($d['ton'] ?? 'ton-jasny') . '" id="' . $id . '" aria-labelledby="' . $id . '-t"><div class="container"><div class="kl__head"><h2 id="' . $id . '-t">' . hn($d['h2']) . '</h2>'
       . (!empty($d['foto']) ? '<div class="kl__foto">' . pic($d['foto'], $d['alt'], '(min-width: 900px) 640px, 100vw') . '</div>' : '') . '</div><ol class="kl__list">';
    foreach ($d['kroki'] as $i => $z) { [$t, $o2] = $z; $o .= '<li><span class="kl__n" aria-hidden="true">' . nn($i) . '</span>' . ik($z[2] ?? null, 'ik ik--lista') . '<h3>' . e($t) . '</h3><p>' . e($o2) . '</p></li>'; }
    return $o . '</ol></div></section>';
}
