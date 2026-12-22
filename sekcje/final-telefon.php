<?php
// Zakończenie: duży nagłówek, gigantyczny numer telefonu, przyciski, zdjęcie w kształcie.
// Dane: id, ton, h2, tekst, akcje, foto?, alt?
function s_final_telefon(array $d): string {
    $id = e($d['id']);
    return '<section class="ft sekcja ' . e($d['ton'] ?? 'ton-akcent') . '" id="' . $id . '" aria-labelledby="' . $id . '-t"><div class="container ft__grid"><div><h2 id="' . $id . '-t">' . hn($d['h2']) . '</h2><p class="ft__txt">' . e($d['tekst']) . '</p>'
        . tel_link('tel ft__tel') . akcje($d['akcje']) . '</div>'
        . (!empty($d['foto']) ? '<div class="ft__foto">' . pic($d['foto'], $d['alt'], '(min-width: 900px) 760px, 140vw') . '</div>' : '') . '</div></section>';
}
