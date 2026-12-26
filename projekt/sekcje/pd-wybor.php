<?php
// „WordPress czy HTML”: 4 pytania po jednym na ekran, wynik od razu. Bez JS zostaje porównanie w dwóch kolumnach. Niczego nie zapisuje.
function s_pd_wybor(array $d): string {
    $q = [['Jak często zmieniasz treści na stronie?', 'Kilka razy w roku', 'Co tydzień lub częściej'],
        ['Kto ma wprowadzać zmiany?', 'Wolę zlecić', 'Chcę robić to sam'],
        ['Będziesz sprzedawać przez stronę?', 'Nie', 'Tak, chcę mieć sklep'],
        ['Masz czas pilnować aktualizacji?', 'Nie', 'Tak albo zlecę opiekę']];
    $o = ''; foreach ($q as $i => [$t, $h, $w]) $o .= '<div class="wy-k" hidden><p class="wy-n">Pytanie ' . ($i + 1) . ' z 4</p><h3 tabindex="-1">' . e($t) . '</h3><p class="wy-o"><button type="button" data-v="H">' . e($h) . '</button><button type="button" data-v="W">' . e($w) . '</button></p></div>';
    $r = function (string $k, string $t, array $b): string { $a = ''; foreach ($b as $i => [$n, $h]) $a .= '<a class="' . ($i ? 'lk' : 'b') . '" href="' . $h . '">' . e($n) . ($i ? ' ' . ikona('arrow-right') : '') . '</a>'; return '<div class="wy-r" data-r="' . $k . '" hidden><h3 tabindex="-1">' . e($t) . '</h3><p class="wy-a">' . $a . '</p></div>'; };
    $kol = function (string $t, array $l): string { $li = ''; foreach ($l as $x) $li .= '<li>' . e($x) . '</li>'; return '<div><h3>' . e($t) . '</h3><ul>' . $li . '</ul></div>'; };
    $html = $d['html_link'] ?? ['Zobacz strony HTML', '/strony-html/'];
    return '<section class="sek wy' . (empty($d['ciemne']) ? ' jasna' : '') . '" aria-labelledby="wy-h"><div class="wew"><h2 id="wy-h">' . e($d['h2']) . '</h2>'
        . '<div class="wy-por">' . $kol('Strona HTML wystarczy, gdy', ['treści zmieniają się kilka razy w roku', 'zmiany wolisz zlecić', 'nie sprzedajesz przez stronę', 'nie chcesz pilnować aktualizacji']) . $kol('WordPress będzie lepszy, gdy', ['dodajesz treści co tydzień lub częściej', 'chcesz zmieniać stronę sam', 'planujesz sklep', 'zadbasz o aktualizacje albo zlecisz opiekę']) . '</div>'
        . '<div class="wy-q" hidden><p class="wy-sw" aria-hidden="true"><span>HTML</span><i></i><span>WordPress</span></p><div class="wy-p">' . $o . '</div><div aria-live="polite">'
        . $r('W', 'WordPress będzie lepszy. Sam dodasz produkty, wpisy i zdjęcia.', [['Wypełnij brief', '/wycena-strony-internetowej/'], ['Pakiety opieki', '/pakiety-obsluga-wordpress/']])
        . $r('H', 'Wystarczy strona HTML. Nic nie aktualizujesz, a zmiany wprowadzamy za Ciebie.', [$html, ['odprojektudorealizacji.pl', 'https://odprojektudorealizacji.pl/']])
        . '</div><button class="wy-od" type="button" hidden>Jeszcze raz</button></div></div></section>';
}
