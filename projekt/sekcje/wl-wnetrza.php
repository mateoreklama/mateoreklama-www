<?php
function s_wl_wnetrza(array $d): string {
    return '<section class="sek wn" aria-labelledby="wn-h"><div class="wew wn-g"><h2 id="wn-h">' . e($d['h2']) . '</h2><div><p>' . e($d['tekst']) . '</p><p class="lead">' . e($d['dopisek']) . '</p></div></div></section>';
}
