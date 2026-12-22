<?php
// Pasek haseł: spokojna pętla z zakresem prac, pauza na hover i focus. Druga kopia jest ukryta dla czytników.
// Dane: id, ton, nazwa (aria-label), slowa[]
function s_pasek_hasel(array $d): string {
    $lista = function (bool $ukryta) use ($d): string {
        $o = '<ul class="ph__list" role="list"' . ($ukryta ? ' aria-hidden="true"' : '') . '>';
        foreach ($d['slowa'] as $s) { $o .= '<li>' . e($s) . '</li>'; }
        return $o . '</ul>';
    };
    return '<section class="ph ' . e($d['ton'] ?? 'ton-kolor') . '" id="' . e($d['id']) . '" aria-label="' . e($d['nazwa']) . '"><div class="ph__track">' . $lista(false) . $lista(true) . '</div></section>';
}
