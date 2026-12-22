<?php
// Wiersze oferty: numer, nazwa z krótkim opisem, miniatura i strzałka; każdy wiersz to link do podstrony usługi.
// Dane: id, ton, h2, lead, ids[id usługi], link? (jeden adres dla wszystkich wierszy, np. /kontakt w wersji firmowej)
function s_oferta_wiersze(array $d): string {
    global $S;
    $id = e($d['id']);
    $o = '<section class="ow sekcja ' . e($d['ton'] ?? 'ton-jasny') . '" id="' . $id . '" aria-labelledby="' . $id . '-t"><div class="container ow__grid"><div class="ow__side"><h2 id="' . $id . '-t">' . hn($d['h2']) . '</h2><p>' . e($d['lead']) . '</p></div><ul class="ow__rows" role="list">';
    foreach ($d['ids'] as $i => $uid) {
        $u = bento_usluga($uid);
        $o .= '<li><a class="ow__row" href="' . e($d['link'] ?? $u['slug']) . '"><span class="ow__n">' . nn($i + ($d['start'] ?? 0)) . '</span><span class="ow__main"><span class="ow__t">' . e($u['nazwa']) . '</span><span class="ow__d">' . e($u['krotko']) . '</span></span>'
            . '<span class="ow__img">' . pic($u['foto'], $u['alt'], '240px') . '</span><span class="ow__go" aria-hidden="true"></span></a></li>';
    }
    return $o . '</ul></div></section>';
}
