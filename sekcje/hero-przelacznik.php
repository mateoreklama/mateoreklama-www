<?php
// Hero z przełącznikiem etapów lub wariantów (podpis strony): nagłówek po lewej, po prawej zdjęcie, które zmienia się po wyborze etapu (radio + :has, bez JS).
// Dane: h1, lead, akcje[[tekst, href]], legenda, foto (zdjęcie domyślne = ostatni etap, ładowane z priorytetem), alt, etapy[{label, foto, alt, tekst}] (4 etapy), start (indeks etapu domyślnego)
function s_hero_przelacznik(array $d): string {
    $n = count($d['etapy']);
    $def = $d['start'] ?? $n - 1;
    $o = '<section class="he ton-ciemny" aria-labelledby="hero-t"><div class="container he__grid"><div class="he__txt"><h1 id="hero-t">' . hn($d['h1']) . '</h1><p class="he__lead">' . e($d['lead']) . '</p>' . akcje($d['akcje']) . '</div>';
    $o .= '<div class="he__stage"><fieldset class="he__tabs"><legend class="he__leg">' . e($d['legenda']) . '</legend><div class="he__row">';
    foreach ($d['etapy'] as $i => $et) {
        $id = 'he-' . ($i + 1);
        $o .= '<input class="sr-only' . ($i === $def ? ' he__in--def' : '') . '" type="radio" name="etap" id="' . $id . '"' . ($i === $def ? ' checked' : '') . '><label for="' . $id . '"><span class="he__num">' . nn($i) . '</span>' . e($et['label']) . '</label>';
    }
    $o .= '</div></fieldset><div class="he__frame">';
    foreach ($d['etapy'] as $i => $et) {
        $o .= '<span class="he__img he__img-' . ($i + 1) . ($i === $def ? ' he__img--def' : '') . '">' . pic($et['foto'], $et['alt'], '(min-width: 900px) 700px, 100vw', '', $i === $def) . '</span>';
    }
    $o .= '</div><div class="he__bar" aria-hidden="true"><span></span></div><div class="he__cap" aria-live="polite">';
    foreach ($d['etapy'] as $i => $et) {
        $o .= '<p class="he__cap-' . ($i + 1) . ($i === $def ? ' he__cap--def' : '') . '">' . e($et['tekst']) . '</p>';
    }
    return $o . '</div></div></div></section>';
}
