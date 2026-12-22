<?php
function s_wl_faq(array $d, array $p): string {
    global $S; $o = '';
    foreach ($p['faq_lista'] ?? $S['faq'] as $i => [$q, $a]) { $o .= '<details name="faq"' . ($i ? '' : ' open') . '><summary>' . e($q) . '<i aria-hidden="true"></i></summary><p>' . e($a) . '</p></details>'; }
    return '<section class="sek fq" aria-labelledby="fq-h"><div class="wew fq-g"><h2 id="fq-h">' . e($d['h2']) . '</h2><div>' . $o . '</div></div></section>';
}
