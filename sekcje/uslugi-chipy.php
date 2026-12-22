<?php
// Pozostałe usługi jako duże piguły-linki ze strzałką (bez bieżącej usługi z $p['usluga_id']).
// Dane: id, ton, h2
function s_uslugi_chipy(array $d, array $p): string {
    global $S;
    $id = e($d['id']);
    $o = '<section class="uc sekcja ' . e($d['ton'] ?? 'ton-plaski') . '" id="' . $id . '" aria-labelledby="' . $id . '-t"><div class="container"><h2 id="' . $id . '-t">' . hn($d['h2']) . '</h2><ul class="uc__list" role="list">';
    foreach ($S['uslugi'] as $u) {
        if ($u['id'] === ($p['usluga_id'] ?? '')) continue;
        $o .= '<li><a href="' . e($u['slug']) . '">' . ik($u['ikona'] ?? null, 'ik ik--chip') . e($u['nazwa']) . '</a></li>';
    }
    return $o . '</ul></div></section>';
}
