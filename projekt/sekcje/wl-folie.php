<?php
function s_wl_folie(array $d): string {
    $th = ''; foreach ($d['glowa'] as $h) { $th .= '<th scope="col">' . e($h) . '</th>'; }
    $tr = ''; foreach ($d['wiersze'] as $w) { $tr .= '<tr><th scope="row">' . e(array_shift($w)) . '</th>'; foreach ($w as $k) $tr .= '<td>' . e($k) . '</td>'; $tr .= '</tr>'; }
    $link = empty($d['link']) ? '' : '<a class="lk" href="' . $d['link'][1] . '">' . e($d['link'][0]) . ' ' . ikona('arrow-right') . '</a>';
    return '<section class="sek fo' . (empty($d['ciemne']) ? '' : ' fo--s') . '" aria-labelledby="' . $d['id'] . '"><div class="wew"><span class="kolo">' . ikona($d['ikona']) . '</span><h2 id="' . $d['id'] . '">' . e($d['h2']) . '</h2><p class="lead">' . e($d['tekst']) . '</p><table class="tabela fo-t"><thead><tr>' . $th . '</tr></thead><tbody>' . $tr . '</tbody></table><p class="lead">' . e($d['dopisek']) . '</p>' . $link . '</div></section>';
}
