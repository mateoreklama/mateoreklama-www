<?php
function s_wl_przyklad(array $d): string {
    return '<section class="sek pr" aria-labelledby="pr-h"><div class="wew pr-g"><figure class="pr-f">' . pic('taniej-auto-front', 'Szyld z dibondu nad oknami biura Taniej Auto', '(max-width: 960px) 100vw, 40vw') . '</figure><div><h2 id="pr-h">' . e($d['h2']) . '</h2><p>' . e($d['tekst']) . '</p><a class="lk" href="/realizacja/oklejenie-witryny-biura-szyld-litery-3d/">Zobacz zdjęcia z tej realizacji ' . ikona('arrow-right') . '</a><figure class="cyt"><blockquote>' . e($d['cytat']) . '</blockquote><figcaption>' . e($d['kto']) . ', <a href="https://www.google.com/maps/place/?q=place_id:ChIJ_96uB541GkcRp7WLrNUOYnU">opinia z Google</a></figcaption></figure></div></div></section>';
}
