<?php
// Zakres prac: przyklejony nagłówek i akapity po lewej, lista kontrolna z krótkimi opisami po prawej.
// Dane: id, ton, h2, akapity[], lista[[tytul, opis]], akcje?
function s_zakres_split(array $d): string {
    $id = e($d['id']);
    $o = '<section class="zk sekcja ' . e($d['ton'] ?? 'ton-jasny') . '" id="' . $id . '" aria-labelledby="' . $id . '-t"><div class="container zk__grid"><div class="zk__side"><h2 id="' . $id . '-t">' . hn($d['h2']) . '</h2>';
    foreach ($d['akapity'] as $a) { $o .= '<p>' . e($a) . '</p>'; }
    if (!empty($d['akcje'])) { $o .= akcje($d['akcje']); }
    $o .= '</div><ul class="zk__list" role="list">';
    foreach ($d['lista'] as $z) { [$t, $op] = $z; $o .= '<li>' . ik($z[2] ?? null, 'ik ik--lista') . '<h3>' . e($t) . '</h3><p>' . e($op) . '</p></li>'; }
    return $o . '</ul></div></section>';
}
