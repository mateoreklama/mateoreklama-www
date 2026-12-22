<?php
function naglowek_projektu(string $cur, string $logo): string {
    global $S; $f = $S['firma']; $li = '';
    foreach ($S['menu'] as [$n, $h]) { $li .= '<li><a href="' . $h . '"' . ($h === $cur ? ' aria-current="page"' : '') . '>' . e($n) . '</a></li>'; }
    $li .= '<li class="nav__tel"><a href="tel:' . $f['telefon_tel'] . '">' . nowrap($f['telefon']) . '</a></li>';
    return '<a class="skip-link" href="#tresc">Przejdź do treści</a><header class="site-header nag"><div class="wrapx">'
        . '<a class="marka" href="/">MATEOREKLAMA</a>'
        . '<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav" aria-label="Otwórz menu"><span class="nav-toggle__bars" aria-hidden="true"></span></button>'
        . '<nav class="nav" id="nav" aria-label="Menu główne"><ul class="nav__list">' . $li . '</ul></nav></div></header>';
}
