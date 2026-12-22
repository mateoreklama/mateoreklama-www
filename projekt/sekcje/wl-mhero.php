<?php
function s_wl_mhero(array $d): string {
    return '<section class="mh" aria-labelledby="mh-h"><div class="mh-t"><h1 id="mh-h">' . e($d['h1']) . '</h1><p>' . e($d['lead']) . '</p><a class="b" href="#kontakt">Wyceń projekt</a></div>'
    . '<figure class="mh-f">' . pic('taniej-auto-bok', 'Oklejona witryna biura Taniej Auto w kolorach marki', '(max-width: 960px) 100vw, 45vw', '', true) . '<figcaption>Taniej Auto, witryna i szyld w naszym wykonaniu</figcaption></figure></section>';
}
