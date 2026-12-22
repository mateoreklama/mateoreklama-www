<?php
// Jedno zdjęcie z ukośnym szwem między stanem surowym a wykończonym; szew to linia podziału w kolorze akcentu, trzy punkty opisują, co widać.
// Dane: id, ton, h2, lead, foto, alt, punkty[[klucz(po|przed), tytul, opis]] (3 punkty; położenia w CSS `.pp__pin--n0..n2` dopasowane do zdjęcia, przy innym zdjęciu popraw je w kierunku)
function s_przed_po(array $d): string {
    $id = e($d['id']);
    $o = '<section class="pp sekcja ' . e($d['ton'] ?? 'ton-ciemny') . '" id="' . $id . '" aria-labelledby="' . $id . '-t"><div class="container">'
       . '<div class="pp__head"><h2 id="' . $id . '-t">' . hn($d['h2']) . '</h2><p>' . e($d['lead']) . '</p></div>'
       . '<div class="pp__frame">' . pic($d['foto'], $d['alt'], '(min-width: 900px) 1248px, 100vw')
       . '<svg class="pp__seam pp__seam--d" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true" focusable="false"><line x1="25.1" y1="100" x2="71.3" y2="0" pathLength="1" vector-effect="non-scaling-stroke"/></svg>'
       . '<svg class="pp__seam pp__seam--m" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true" focusable="false"><line x1="15.5" y1="100" x2="81" y2="0" pathLength="1" vector-effect="non-scaling-stroke"/></svg>'
       . '<span class="pp__tag pp__tag--po" aria-hidden="true">Po</span><span class="pp__tag pp__tag--przed" aria-hidden="true">Przed</span>';
    foreach ($d['punkty'] as $i => [$k, $t, $opis]) {
        $o .= '<div class="pp__pin pp__pin--' . e($k) . ' pp__pin--n' . $i . '"><button type="button" class="pp__dot" aria-describedby="' . $id . '-p' . $i . '"><span class="sr-only">' . e($t) . '</span></button><div class="pp__tip" role="tooltip" id="' . $id . '-p' . $i . '"><strong>' . e($t) . '</strong><span>' . e($opis) . '</span></div></div>';
    }
    return $o . '</div></div></section>';
}
