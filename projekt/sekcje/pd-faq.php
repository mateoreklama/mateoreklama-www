<?php
// FAQ w grupach (strona /faq/). Schemat FAQPage powstaje z $p['faq_lista'].
function s_pd_faq(array $d): string {
    static $n = 0; $id = 'gf-' . (++$n); $o = '';
    foreach ($d['lista'] as [$q, $a]) $o .= '<details name="' . $id . '"><summary>' . e($q) . '<i aria-hidden="true"></i></summary><p>' . e($a) . '</p></details>';
    return '<section class="sek fq fq--g" aria-labelledby="' . $id . '"><div class="wew fq-g"><h2 id="' . $id . '">' . e($d['h2']) . '</h2><div>' . $o . '</div></div></section>';
}
