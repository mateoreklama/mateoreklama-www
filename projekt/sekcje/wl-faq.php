<?php
function s_wl_faq(array $d, array $p): string {
    global $S; $o = '';
    foreach ($p['faq_lista'] ?? $S['faq'] as $i => [$q, $a]) { $o .= '<details name="faq"' . ($i ? '' : ' open') . '><summary>' . e($q) . '<i aria-hidden="true"></i></summary><p>' . e($a) . '</p></details>'; }
    return '<section class="sek fq" aria-labelledby="fq-h"><div class="wew fq-g"><div class="fq-l"><h2 id="fq-h">' . e($d['h2']) . '</h2>' . (empty($d['dopisek']) ? '' : '<div class="fq-d"><p>' . e($d['dopisek']) . '</p><a class="lk" href="/faq/">Wszystkie pytania i odpowiedzi ' . ikona('arrow-right') . '</a><a class="lk" href="tel:' . $S['firma']['telefon_tel'] . '">' . ikona('phone') . ' <span class="nowrap">507&nbsp;513&nbsp;486</span></a></div>') . '</div><div>' . $o . '</div></div></section>';
}
