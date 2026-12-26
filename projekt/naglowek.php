<?php
// Nagłówek: na komputerze „Oferta” z panelem 6 usług, na telefonie pełnoekranowa lista (wersja 3 z plany/menu-3-wersje.html). Obsługa w statyczne/main.js.
function naglowek_projektu(string $cur, string $logo): string {
    global $S; $f = $S['firma']; $li = '';
    foreach ($S['menu'] as [$n, $h]) {
        $a = '<a class="mn-l" href="' . $h . '"' . ($h === $cur ? ' aria-current="page"' : '') . '>' . e($n) . '</a>';
        if ($h !== '/oferta/') { $li .= '<li>' . $a . '</li>'; continue; }
        $u = '';
        foreach ($S['uslugi'] as $x) $u .= '<li><a href="' . $x['slug'] . '"' . ($x['slug'] === $cur ? ' aria-current="page"' : '') . '>' . ikona($x['ikona']) . '<span><b>' . e($x['menu']) . '</b><small>' . e($x['opis']) . '</small></span></a></li>';
        $li .= '<li class="mn-of">' . $a . '<button class="mn-dd" type="button" aria-expanded="false" aria-controls="mn-uslugi" aria-label="Pokaż listę usług"><i aria-hidden="true"></i></button><div class="mn-ro" id="mn-uslugi"><ul>' . $u . '</ul></div></li>';
    }
    $soc = '';
    foreach (['Facebook' => 'facebook-logo', 'Instagram' => 'instagram-logo', 'TikTok' => 'tiktok-logo'] as $n => $ik) $soc .= '<a href="' . $f['same_as'][count(explode('<a ', $soc)) - 1] . '" aria-label="' . $n . '">' . ikona($ik) . '</a>';
    return '<a class="skip-link" href="#tresc">Przejdź do treści</a><header class="site-header nag"><div class="wrapx">'
        . '<a class="marka" href="/">MATEOREKLAMA</a>'
        . '<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav" aria-label="Otwórz menu"><span class="nav-toggle__bars" aria-hidden="true"></span></button>'
        . '<nav class="nav" id="nav" aria-label="Menu główne"><ul class="mn-list">' . $li . '</ul>'
        . '<div class="mn-st"><a class="mn-tel" href="tel:' . $f['telefon_tel'] . '">' . ikona('phone') . nowrap($f['telefon']) . '</a><div class="mn-soc">' . $soc . '</div></div></nav></div></header>';
}
