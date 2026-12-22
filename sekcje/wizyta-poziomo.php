<?php
// Kroki wizyty: ciemna sekcja; na szerokim ekranie przypięta i przewijana w poziomie (premium.js), na telefonie natywny pas z przyciąganiem. Bez JS to też przewijany pas.
// Dane: id, ton, h2, lead, kroki[[tytul, opis]]
function s_wizyta_poziomo(array $d): string {
    $id = e($d['id']);
    $o = '<section class="wiz ' . e($d['ton'] ?? 'ton-ciemny') . '" id="' . $id . '" aria-labelledby="' . $id . '-t"><div class="wiz__wrap"><section class="wiz__track" tabindex="0" aria-label="Kroki wizyty, przewijane w poziomie">'
       . '<div class="wiz__panel wiz__intro"><h2 id="' . $id . '-t">' . hn($d['h2']) . '</h2><p>' . e($d['lead']) . '</p></div><ol class="wiz__kroki r-grupa" role="list">';
    foreach ($d['kroki'] as $i => [$t, $op]) { $o .= '<li class="wiz__panel wiz__krok"><span class="wiz__nr" aria-hidden="true">' . nn($i) . '</span><h3>' . e($t) . '</h3><p>' . e($op) . '</p></li>'; }
    return $o . '</ol></section><div class="wiz__bar" aria-hidden="true"><i></i></div></div></section>';
}
