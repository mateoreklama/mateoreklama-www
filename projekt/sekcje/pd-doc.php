<?php
function s_pd_doc(array $d, array $p): string {
    $o = '';
    foreach ($d['bloki'] as [$h, $ak]) { $o .= '<h2>' . e($h) . '</h2>'; foreach ($ak as $a) $o .= is_array($a) ? '<ul class="bl-l">' . implode('', array_map(fn($x) => '<li>' . e($x) . '</li>', $a)) . '</ul>' : '<p>' . e($a) . '</p>'; }
    return '<article class="doc">' . crumbs($p['breadcrumb']) . '<h1>' . e($d['h1']) . '</h1>' . $o . '</article>';
}
