<?php
// Etapy: przyklejony nagłówek po lewej, po prawej pionowa lista z dużymi cyframi (jedyne miejsce z numeracją na stronie).
// Dane: id, ton, h2, kroki[[tytul, opis]]
function s_etapy_sticky(array $d): string {
    $id = e($d['id']);
    $o = '<section class="ep sekcja ' . e($d['ton'] ?? 'ton-akcent') . '" id="' . $id . '" aria-labelledby="' . $id . '-t"><div class="container ep__grid"><h2 id="' . $id . '-t">' . hn($d['h2']) . '</h2><ol class="ep__list">';
    foreach ($d['kroki'] as $i => [$t, $opis]) { $o .= '<li><span class="ep__n" aria-hidden="true">' . ($i + 1) . '</span><div><h3>' . e($t) . '</h3><p>' . e($opis) . '</p></div></li>'; }
    return $o . '</ol></div></section>';
}
