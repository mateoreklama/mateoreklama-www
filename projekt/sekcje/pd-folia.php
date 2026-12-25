<?php
// Realizacje: folia zrywana przewijaniem (WebGL, 3 prace), pod nią stół ze wszystkimi pracami i karta pracy (25.12.2026).
// Bez JS i przy ograniczonym ruchu: siatka plakatów. Dane karty biorą się ze stron projektów w strona.json.
function fol_url(string $n): string { global $IMG; return '/assets/img/' . $n . '-' . max($IMG[$n]['ws']) . '.webp'; }
function fol_tusz(string $hex): string {
    $l = 0; foreach ([[1, .2126], [3, .7152], [5, .0722]] as [$o, $w]) { $c = hexdec(substr($hex, $o, 2)) / 255; $l += $w * ($c <= .03928 ? $c / 12.92 : (($c + .055) / 1.055) ** 2.4); }
    return ($l + .05) / .055 > 1.03 / ($l + .05) ? 'c' : 'j';
}
function s_pd_folia(array $d, array $p): string {
    global $S, $IMG; $wg = []; foreach ($S['strony'] as $x) $wg[$x['slug']] = $x['sekcje'][0];
    $l = '';
    foreach ($d['lista'] as $f) {
        $k = substr($f['foto'], 2); $foto = $f['foto'];
        foreach (["g-$k", "r-$k-f1"] as $n) if (isset($IMG[$n])) { $foto = $n; break; }
        $karta = ['foto' => fol_url($foto)];
        if (!empty($f['link']) && ($f['grupa'] === 'www' || !empty($f['pelna']))) {
            $c = $wg[$f['link']]; $karta['opis'] = is_array($c['opis']) ? $c['opis'][0] : $c['opis'];
            $karta['meta'] = array_slice($c['meta'], 0, 4); $karta['zakres'] = array_slice($c['zakres'], 0, 4);
            if (!empty($c['adres'])) $karta['adres'] = $c['adres'];
        }
        if (!empty($f['tekst'])) $karta['opis'] = $f['tekst'];
        if ($f['grupa'] === 'www' && isset($IMG["r-$k-d"])) { $karta['strona'] = fol_url("r-$k-d"); if (isset($IMG["r-$k-m1"])) $karta['tel'] = fol_url("r-$k-m1"); }
        $in = pic($f['foto'], $f['alt'], '(max-width: 50rem) 60vw, 24rem') . '<span class="fl-p"><b>' . e($f['nazwa']) . '</b> <span>' . e($f['opis']) . '</span></span>';
        $l .= '<li data-kolor="' . $f['kolor'] . '" data-tusz="' . fol_tusz($f['kolor']) . '"' . (isset($f['folia']) ? ' data-folia="' . $f['folia'] . '"' : '') . ' data-karta="' . e(json_encode($karta, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES)) . '">' . (empty($f['link']) ? '<div class="fl-k">' . $in . '</div>' : '<a class="fl-k" href="' . $f['link'] . '">' . $in . '</a>') . '</li>';
    }
    return '<section class="fl" aria-labelledby="fl-h"><div class="fl-s"><div class="fl-t"><h1 id="fl-h">' . e($d['h1']) . '</h1><p>' . e($d['lead']) . '</p></div><ul class="fl-l">' . $l . '</ul><p class="fl-w" hidden>' . e($d['stol']) . '</p></div></section>';
}
