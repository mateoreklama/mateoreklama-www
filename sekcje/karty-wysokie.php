<?php
// Wysokie karty usług ze zdjęciem i tytułem na zdjęciu; na telefonie przewijane w poziomie.
// Dane: id, ton, h2, lead, karty[{foto, alt, tytul, opis, cena, href}], link?[tekst, href]
function s_karty_wysokie(array $d): string {
    $o = '<section class="kp sekcja ' . e($d['ton'] ?? 'ton-plaski') . '" id="' . e($d['id']) . '" aria-labelledby="' . e($d['id']) . '-t"><div class="container"><div class="kp__head"><h2 id="' . e($d['id']) . '-t">' . hn($d['h2']) . '</h2>'
       . (!empty($d['lead']) ? '<p>' . e($d['lead']) . '</p>' : '') . '</div><ul class="kp__row" role="list">';
    foreach ($d['karty'] as $k) {
        $o .= '<li><a class="kp__card" href="' . e($k['href']) . '"><span class="kp__img">' . pic($k['foto'], $k['alt'], '(min-width: 900px) 1000px, 150vw') . '</span>'
            . '<span class="kp__txt">' . ik($k['ikona'] ?? null, 'ik ik--karta') . '<span class="kp__t">' . e($k['tytul']) . '</span><span class="kp__d">' . e($k['opis']) . '</span><span class="cena" data-assumed>' . cena($k['cena']) . '</span></span></a></li>';
    }
    $o .= '</ul>' . (!empty($d['link']) ? '<p class="kp__more"><a class="strzalka" href="' . e($d['link'][1]) . '">' . e($d['link'][0]) . '</a></p>' : '') . '</div></section>';
    return $o;
}
