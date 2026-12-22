<?php
// Realizacje: jedna sekcja na projekt, naprzemiennie zdjęcie z lewej i z prawej; nagłówek, meta pod nagłówkiem, opis, zakres jako pigułki.
// Dane: realizacje[{id, h2, miejsce, tekst, zakres[], foto, alt, usluga (id usługi do linku)}]
function s_realizacje_siatka(array $d): string {
    $o = '';
    foreach ($d['realizacje'] as $i => $r) {
        $u = bento_usluga($r['usluga']);
        $id = e($r['id']);
        $o .= '<section class="rs sekcja ' . ($i % 2 ? 'ton-plaski rs--r' : 'ton-jasny') . '" id="' . $id . '" aria-labelledby="' . $id . '-t"><div class="container rs__grid"><div class="rs__foto">' . pic($r['foto'], $r['alt'], '(min-width: 900px) 760px, 100vw') . '</div>'
            . '<div class="rs__body"><h2 id="' . $id . '-t">' . e($r['h2']) . '</h2><p class="rs__meta" data-assumed>' . e($r['miejsce']) . '</p><p>' . e($r['tekst']) . '</p><ul class="rs__tags" role="list">';
        foreach ($r['zakres'] as $z) { $o .= '<li>' . e($z) . '</li>'; }
        $o .= '</ul><p class="rs__more"><a class="strzalka" href="' . e($u['slug']) . '">' . e($u['nazwa']) . '</a></p></div></div></section>';
    }
    return $o;
}
