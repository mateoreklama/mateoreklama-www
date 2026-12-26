<?php
// Strona projektu (25.12.2026, PLAN-PROJEKTY.md): kolor klienta, przewijany zrzut, telefony. Układy: bok, dol, telefony, foto.
// Barwy: klasa .kl-<klucz bez r-> w @layer tokens kierunku.
function s_pd_strona(array $d, array $p): string {
    global $S, $IMG;
    $u = $d['uklad']; $n = $d['nazwa']; $klucz = substr((string)array_search($p, $S['strony'], true), 2);
    $k = 'ps kl-' . $klucz;
    $foto = $u === 'foto';
    // Zrzuty z dawnych galerii (kwadrat i 780×1200) mają inne proporcje niż pełne zrzuty.
    $kw = !$foto && $IMG[$d['desk']]['h'] < $IMG[$d['desk']]['w'] * 1.4;
    $tel = function (string $z, int $i, bool $eager = false) use ($n, $IMG): string {
        $f = $IMG[$z]['w'] / $IMG[$z]['h'] > .55 ? ' ps-tel--f' : '';
        return '<div class="ps-tel ps-tel--' . $i . $f . '">' . pic($z, $n . ' na telefonie, widok ' . $i, '(max-width: 50rem) 45vw, 18rem', '', $eager) . '</div>';
    };
    $okno = $foto ? '' : '<section class="ps-okno' . ($kw ? ' ps-okno--kw' : '') . '" tabindex="0" aria-label="Zrzut strony ' . e($n) . ', można przewijać">' . pic($d['desk'], 'Strona ' . $n . ' na komputerze', $u === 'dol' ? '100vw' : '(max-width: 50rem) 100vw, 52vw', '', true) . '</section>';
    if ($foto) $v = pic($d['zdjecia'][0][0], $d['zdjecia'][0][1], '(max-width: 50rem) 100vw, 50vw', '', true);
    elseif ($u === 'telefony') { $v = ''; foreach ($d['mob'] as $i => $z) $v .= $tel($z, $i + 1, true); }
    else $v = $okno . ($u === 'bok' ? $tel($d['mob'][0], 1, true) : '');

    $o = '<section class="' . $k . ' ps-h ps-h--' . $u . (isset($d['poz']) ? ' ps-pz' . $d['poz'] : '') . ' ps--' . fol_tusz($d['kolor']) . '" aria-labelledby="ps-h"><div class="ps-t">' . crumbs($p['breadcrumb'], $p['rodzic'] ?? null);
    $o .= '<h1 id="ps-h" class="ps-w' . $d['szer'] . '"><b>' . e($d['h1'][0]) . '</b> <span><span class="ps-sr">: </span>' . e($d['h1'][1]) . '</span></h1>';
    $o .= '<div class="ps-p"><p class="lead">' . e($d['lead']) . '</p><p class="ps-a">' . (empty($d['adres']) ? '' : '<a class="ps-b" href="' . e($d['adres']) . '" rel="noopener">Otwórz stronę ' . ikona('arrow-up-right') . '</a>') . '<a class="lk" href="/realizacje/">Wszystkie realizacje</a></p></div></div><div class="ps-v">' . $v . '</div></section>';

    // Opis: pierwsze zdanie jako nagłówek.
    $z = preg_split('/(?<=[.!?])\s+(?=\p{Lu})/u', $d['opis'][0], 2);
    $reszta = array_merge(isset($z[1]) ? [$z[1]] : [], array_slice($d['opis'], 1));
    $t = ''; foreach ($reszta as $a) $t .= '<p>' . e($a) . '</p>';
    $m = ''; foreach ($d['meta'] as [$a, $b]) $m .= '<div><dt>' . e($a) . '</dt><dd>' . e($b) . '</dd></div>';
    $o .= '<section class="' . $k . ' ps-o" aria-labelledby="ps-o"><div><h2 id="ps-o"' . (mb_strlen($z[0]) > 105 ? ' class="ps-dlugi"' : '') . '>' . e($z[0]) . '</h2>' . $t . '</div><dl>' . $m . '</dl></section>';

    // Kadry: zbliżenia zrzutu albo kolejne zdjęcia realizacji.
    $kd = '';
    if ($foto) foreach ($d['dalej'] as $i => $q) $kd .= '<div class="ps-kr"><div class="ps-ko ps-ko--f">' . pic($d['zdjecia'][$i + 1][0], $d['zdjecia'][$i + 1][1], '(max-width: 50rem) 100vw, 58vw') . '</div><div class="ps-kt"><h2 id="ps-k' . $i . '">' . e($q['h2']) . '</h2><p>' . e($q['tekst']) . '</p></div></div>';
    else foreach ($d['kadry'] as $i => $q) $kd .= '<div class="ps-kr"><div class="ps-ko' . (empty($q['s']) ? '' : ' ps-ko--s') . '">' . pic($d['desk'], 'Fragment strony ' . $n . ': ' . $q['h2'], '(max-width: 50rem) 100vw, 58vw', 'ky-' . $q['y']) . '</div><div class="ps-kt"><h2 id="ps-k' . $i . '">' . e($q['h2']) . '</h2><p>' . e($q['tekst']) . '</p></div></div>';
    $o .= '<section class="' . $k . ' ps-k" aria-labelledby="ps-k0">' . $kd . '</section>';

    // Telefony i zakres prac.
    $li = ''; foreach ($d['zakres'] as $x) $li .= '<li>' . e($x) . '</li>';
    $tl = '';
    if ($u === 'bok' || $u === 'dol') { foreach (array_slice($d['mob'], -2, null, true) as $i => $z2) $tl .= $tel($z2, $i + 1); $tl = '<div class="ps-d">' . $tl . '</div>'; }
    $o .= '<section class="' . $k . ' ps-z' . ($tl ? '' : ' ps-z--sam') . '" aria-labelledby="ps-z">' . $tl . '<div class="ps-zz"><h2 id="ps-z">Zakres prac</h2><ul>' . $li . '</ul></div></section>';

    // Następny projekt (blok jak w pd-projekt).
    $nx = null; $s = $S['strony'][$d['nastepny']]; $nx = $s['sekcje'][0];
    $nf = $nx['desk'] ?? $nx['zdjecia'][0][0];
    return $o . '<section class="pj kl-' . substr($d['nastepny'], 2) . ' pj-n" aria-labelledby="pj-n"><a href="' . $s['slug'] . '"><span>Następny projekt</span><h2 id="pj-n">' . e($nx['nazwa']) . '</h2><span class="pj-i">' . pic($nf, '', '92vw') . '</span></a></section>';
}
// „szer” w strona.json: szerokość najdłuższego słowa nazwy w połówkach em (dopasowanie wielkości H1).
// Pozycja kadru jako klasa (CSP nie pozwala na style=""); tylko wartości użyte na stronach.
function s_pd_strona_css(array $d): string {
    $o = (isset($d['poz']) ? '.ps-h--foto.ps-pz' . $d['poz'] . ' .ps-v img{object-position:' . $d['poz'] . '% 50%}' : '') . '.ps-w' . $d['szer'] . '{--fit:' . round(192 / $d['szer'], 2) . 'cqi}'; foreach ($d['kadry'] ?? [] as $q) $o .= '.ky-' . $q['y'] . '{object-position:50% ' . $q['y'] . '%}';
    return $o;
}
