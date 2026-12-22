<?php
// Zakres prac jako tabela: nagłówek i akapity w dwóch kolumnach u góry, pod spodem wiersze (tytuł po lewej, opis po prawej) rozdzielone grubą linią.
// Dane: id, ton, h2, akapity[], lista[[tytul, opis]], akcje?
function s_zakres_tabela(array $d): string {
    $id = e($d['id']);
    $o = '<section class="zt sekcja ' . e($d['ton'] ?? 'ton-plaski') . '" id="' . $id . '" aria-labelledby="' . $id . '-t"><div class="container"><div class="zt__head"><h2 id="' . $id . '-t">' . hn($d['h2']) . '</h2><div>';
    foreach ($d['akapity'] as $a) { $o .= '<p>' . e($a) . '</p>'; }
    if (!empty($d['akcje'])) { $o .= akcje($d['akcje']); }
    $o .= '</div></div><dl class="zt__rows">';
    foreach ($d['lista'] as [$t, $op]) { $o .= '<div class="zt__row"><dt>' . e($t) . '</dt><dd>' . e($op) . '</dd></div>'; }
    return $o . '</dl></div></section>';
}
