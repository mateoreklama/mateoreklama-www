<?php
// Linki do pozostałych usług (bez bieżącej): siatka kart z numerem, nazwą, krótkim opisem i strzałką.
// Dane: id, ton, h2, link?[tekst, href]. Bieżąca usługa z $p['usluga_id'].
function s_uslugi_linki(array $d, array $p): string {
    global $S;
    $id = e($d['id']);
    $o = '<section class="ul sekcja ' . e($d['ton'] ?? 'ton-plaski') . '" id="' . $id . '" aria-labelledby="' . $id . '-t"><div class="container"><h2 id="' . $id . '-t">' . hn($d['h2']) . '</h2><ul class="ul__grid" role="list">';
    $i = 0;
    foreach ($S['uslugi'] as $u) {
        if ($u['id'] === ($p['usluga_id'] ?? '')) continue;
        $o .= '<li><a href="' . e($u['slug']) . '"><span class="ul__n">' . nn($i++) . '</span><span class="ul__t">' . e($u['nazwa']) . '</span><span class="ul__d">' . e($u['krotko']) . '</span></a></li>';
    }
    return $o . '</ul></div></section>';
}
