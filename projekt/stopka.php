<?php
function stopka_projektu(array $f, string $logo): string {
    global $S;
    $u = ''; foreach ($S['uslugi'] as $x) { $u .= '<li><a href="' . $x['slug'] . '">' . e($x['nazwa']) . '</a></li>'; }
    $m = ''; foreach (array_merge($S['menu'], [['FAQ', '/faq/'], ['Polityka prywatności', '/polityka-prywatnosci/']]) as [$n, $h]) { $m .= '<li><a href="' . $h . '">' . e($n) . '</a></li>'; }
    return '<footer class="stopka"><div class="szyld"><a href="tel:' . $f['telefon_tel'] . '">' . nowrap($f['telefon']) . '</a></div><div class="sto">'
      . '<div><a class="marka" href="/">MATEOREKLAMA</a><address><p>' . ikona('map-pin') . '<span>' . e($f['ulica']) . ', ' . '<span class="nw">' . e($f['kod'] . ' ' . $f['miasto']) . '</span><br>Spotkania tylko po umówieniu telefonicznym.</span></p>'
      . '<a href="mailto:' . $f['email'] . '">' . ikona('envelope-simple') . e($f['email']) . '</a>'
      . '<a href="' . $f['same_as'][0] . '">' . ikona('facebook-logo') . 'Facebook</a><a href="' . $f['same_as'][1] . '">' . ikona('instagram-logo') . 'Instagram</a><a href="' . $f['same_as'][2] . '">' . ikona('tiktok-logo') . 'TikTok</a></address></div>'
      . '<nav aria-label="Usługi w stopce"><ul>' . $u . '</ul></nav><nav aria-label="Menu w stopce"><ul>' . $m . '</ul></nav>'
      . '<p class="prawa">© 2009–2026 MATEOREKLAMA Mateusz Graczyk, NIP ' . e($f['nip']) . '. Ceny na stronie są cenami netto.</p></div></footer>';
}
