<?php
// FAQ: przyklejony nagłówek i karta z telefonem po lewej, numerowane pytania (<details name>) po prawej. Pytania z $S['faq'] (zawsze 6).
// Dane: id, ton, h2, karta (tekst nad telefonem)
function s_faq(array $d, array $p = []): string {
    global $S;
    $id = e($d['id']);
    $o = '<section class="faq sekcja ' . e($d['ton'] ?? 'ton-plaski') . '" id="' . $id . '" aria-labelledby="' . $id . '-t"><div class="container faq__grid"><div class="faq__side"><h2 id="' . $id . '-t">' . hn($d['h2']) . '</h2>'
       . '<div class="faq__card"><p>' . e($d['karta']) . '</p><p>' . tel_link() . '</p></div></div><div class="faq__list">';
    foreach (($p['faq_lista'] ?? $S['faq']) as [$q, $a]) { $o .= '<details class="faq__item" name="' . $id . '"><summary>' . e($q) . '</summary><p>' . e($a) . '</p></details>'; }
    return $o . '</div></div></section>';
}
