<?php
// Bento oferty: jedna duża karta + cztery średnie ze zdjęciem i tytułem na zdjęciu, pod spodem pasek linków do pozostałych usług (bez zdjęć).
// Dane: id, ton, h2, lead, duza (id usługi), karty[id usługi x4], pasek[id usługi]. Usługi z $S['uslugi'].
function s_bento_oferta(array $d): string {
    $id = e($d['id']);
    $o = '<section class="bo sekcja ' . e($d['ton'] ?? 'ton-plaski') . '" id="' . $id . '" aria-labelledby="' . $id . '-t"><div class="container"><div class="bo__head"><h2 id="' . $id . '-t">' . hn($d['h2']) . '</h2><p>' . e($d['lead']) . '</p></div><ul class="bo__grid" role="list">';
    foreach (array_merge([$d['duza']], $d['karty']) as $i => $uid) {
        $u = bento_usluga($uid);
        $o .= '<li class="' . ($i === 0 ? 'bo__big' : '') . '"><a class="bo__card" href="' . e($u['slug']) . '"><span class="bo__img">' . pic($u['foto'], $u['alt'], $i === 0 ? '(min-width: 900px) 700px, 150vw' : '(min-width: 900px) 520px, 150vw') . '</span>'
            . '<span class="bo__txt"><span class="bo__t">' . e($u['nazwa']) . '</span><span class="bo__d">' . e($u['krotko']) . '</span></span></a></li>';
    }
    $o .= '</ul><ul class="bo__strip" role="list">';
    foreach ($d['pasek'] as $i => $uid) {
        $u = bento_usluga($uid);
        $o .= '<li><a href="' . e($u['slug']) . '"><span class="bo__n">' . nn($i) . '</span><span class="bo__st">' . e($u['nazwa']) . '</span><span class="bo__sd">' . e($u['krotko']) . '</span></a></li>';
    }
    return $o . '</ul><p class="bo__more"><a class="strzalka" href="' . e($d['link'][1]) . '">' . e($d['link'][0]) . '</a></p></div></section>';
}
