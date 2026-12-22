<?php
// Karta zabiegów: wiersze z gigantycznymi nazwami po lewej, po prawej przyklejone zdjęcie zmieniane najechaniem, fokusem i przewijaniem (main.js; bez JS widać pierwsze).
// Dane: id, ton, h2, lead, wiersze[{nazwa, opis, cena, href, foto, alt}]
function s_zabiegi_karta(array $d): string {
    $id = e($d['id']);
    $o = '<section class="zab sekcja ' . e($d['ton'] ?? 'ton-plaski') . '" id="' . $id . '" aria-labelledby="' . $id . '-t"><div class="container"><div class="zab__head"><h2 id="' . $id . '-t">' . hn($d['h2']) . '</h2><p>' . e($d['lead']) . '</p></div><div class="zab__body"><ol class="zab__lista" role="list">';
    foreach ($d['wiersze'] as $i => $w) {
        $o .= '<li class="zab__row"' . ($i === 0 ? ' data-aktywny' : '') . '><a href="' . e($w['href']) . '"><span class="zab__nr" aria-hidden="true">' . nn($i) . '</span><span class="zab__nazwa">' . e($w['nazwa']) . '</span><span class="zab__cena cena" data-assumed>' . cena($w['cena']) . '</span><span class="zab__opis">' . e($w['opis']) . '</span><span class="zab__mini" aria-hidden="true">' . pic($w['foto'], '', '100vw', '', false) . '</span></a></li>';
    }
    $o .= '</ol><div class="zab__foto">';
    foreach ($d['wiersze'] as $i => $w) { $o .= '<div class="zab__ph"' . ($i === 0 ? ' data-aktywny' : '') . '>' . pic($w['foto'], $w['alt'], '(min-width: 900px) 520px, 100vw', '', false) . '</div>'; }
    return $o . '</div></div></div></section>';
}
