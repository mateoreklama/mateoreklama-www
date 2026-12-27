#!/usr/bin/env python3
"""Próbny WordPress z wtyczką i szablonami (na bazie test_playground.py ze skilla wordpress-elementor).
python3 elementor/test.py KATALOG_WYNIKOW [--serwuj] [--zip]
  --zip     instaluje wtyczkę z mateo-wlacznik.zip (domyślnie montuje katalog, żeby poprawki były od razu)
  --serwuj  zostawia serwer na http://127.0.0.1:9400 (strona: /strona-glowna-wlacznik/)"""
import json, os, shutil, signal, subprocess, sys, tempfile, time, urllib.request
from pathlib import Path

E = Path(__file__).resolve().parent
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
work = Path(tempfile.mkdtemp(prefix="wlpg-")); imp = work / "import"; imp.mkdir()
for n in ["naglowek.json", "strona-glowna.json", "stopka.json"]: shutil.copy(E / n, imp / n)
(imp / "import.php").write_text(r"""<?php
require_once '/wordpress/wp-load.php';
require_once ABSPATH . 'wp-admin/includes/nav-menu.php';
wp_set_current_user(1);
$dir = '/wordpress/import'; $czesc = []; $ids = []; $err = []; $plugin = \Elementor\Plugin::$instance; $all = [];
// "Wrogi" kit: fonty i kolory inne niż w projekcie, żeby wyszły przecieki stylów witryny.
$kit = (int) get_option('elementor_active_kit');
$s = get_post_meta($kit, '_elementor_page_settings', true); if (!is_array($s)) $s = [];
$typ = function ($f, $sz) { return ['typography_typography' => 'custom', 'typography_font_family' => $f, 'typography_font_weight' => '600', 'typography_font_size' => ['unit' => 'px', 'size' => $sz]]; };
$s['system_colors'] = [['_id' => 'primary', 'title' => 'P', 'color' => '#C02020'], ['_id' => 'secondary', 'title' => 'S', 'color' => '#2050C0'], ['_id' => 'text', 'title' => 'T', 'color' => '#208040'], ['_id' => 'accent', 'title' => 'A', 'color' => '#8020A0']];
$s['system_typography'] = [];
foreach (['primary' => 30, 'secondary' => 24, 'text' => 19, 'accent' => 18] as $k => $v) $s['system_typography'][] = array_merge(['_id' => $k, 'title' => $k], $typ('Times New Roman', $v));
foreach (['body', 'h1', 'h2', 'h3'] as $k) { $s[$k . '_typography_typography'] = 'custom'; $s[$k . '_typography_font_family'] = 'Courier New'; $s[$k . '_color'] = '#AA5500'; }
$s['link_normal_color'] = '#00AAAA';
update_post_meta($kit, '_elementor_page_settings', $s);
foreach (['naglowek.json', 'strona-glowna.json', 'stopka.json'] as $n) {
  $raw = file_get_contents("$dir/$n");
  $res = $plugin->templates_manager->import_template(['fileName' => $n, 'fileData' => base64_encode($raw)]);
  if (is_wp_error($res)) { $err[] = "$n: " . $res->get_error_message(); continue; }
  // treść tak, jak zapisał ją import Elementora
  $data = json_decode(get_post_meta($res[0]['template_id'], '_elementor_data', true), true);
  if (!$data) { $err[] = "$n: pusty po imporcie"; continue; }
  $czesc[$n] = $data; $ids[$n] = $res[0]['template_id'];
}
$pid = wp_insert_post(['post_type' => 'page', 'post_status' => 'publish', 'post_title' => 'Strona główna Włącznik', 'post_name' => 'strona-glowna-wlacznik']);
foreach (['_elementor_edit_mode' => 'builder', '_elementor_template_type' => 'wp-page', '_elementor_version' => ELEMENTOR_VERSION, '_wp_page_template' => 'elementor_header_footer'] as $k => $v) update_post_meta($pid, $k, $v);
update_post_meta($pid, '_elementor_data', wp_slash(wp_json_encode($czesc['strona-glowna.json'])));
// bez Pro nie ma Theme Buildera: nagłówek i stopkę wstawia pomocniczy mu-plugin w tych samych miejscach
wp_mkdir_p(WPMU_PLUGIN_DIR);
file_put_contents(WPMU_PLUGIN_DIR . '/wl-test.php', '<?php add_filter("hello_elementor_header_footer", "__return_false");'
  . 'function wl_test_szablon($id) { if (is_page("strona-glowna-wlacznik")) echo \\Elementor\\Plugin::$instance->frontend->get_builder_content_for_display($id); }'
  . 'add_action("elementor/page_templates/header-footer/before_content", function () { wl_test_szablon(' . (int) $ids['naglowek.json'] . '); }, 5);'
  . 'add_action("elementor/page_templates/header-footer/after_content", function () { wl_test_szablon(' . (int) $ids['stopka.json'] . '); }, 20);');
// stara strona do sprawdzenia, że wtyczka jej nie dotyka
wp_insert_post(['post_type' => 'page', 'post_status' => 'publish', 'post_title' => 'Stara', 'post_name' => 'stara', 'post_content' => '<p>stara strona</p>']);
// prawdziwe menu w obu lokalizacjach
function wl_menu($nazwa, $miejsce, $poz) {
  $id = wp_create_nav_menu($nazwa);
  foreach ($poz as $p) wp_update_nav_menu_item($id, 0, ['menu-item-title' => $p[0], 'menu-item-url' => home_url($p[1]), 'menu-item-description' => $p[2] ?? '', 'menu-item-classes' => $p[3] ?? '', 'menu-item-status' => 'publish']);
  $l = get_theme_mod('nav_menu_locations', []); $l[$miejsce] = $id; set_theme_mod('nav_menu_locations', $l);
}
wl_menu('WL glowne', 'wl-glowne', [['Oferta', '/oferta/'], ['Realizacje', '/realizacje/'], ['Cennik', '/cennik-projekty-graficzne/'], ['O nas', '/o-nas/'], ['Kontakt', '/kontakt/']]);
wl_menu('WL oferta', 'wl-oferta', [['Strony WordPress', '/tworzenie-stron-internetowych/', 'Strony i sklepy, które sam zaktualizujesz.', 'ik-browser'], ['Strony HTML', '/strony-html/', 'Strona bez wtyczek i aktualizacji.', 'ik-code'], ['Projekty graficzne', '/projekty-graficzne-materialow-reklamowych/', 'Logo, wizytówki, ulotki i menu.', 'ik-pen-nib'], ['Druk reklam', '/druk-materialow-reklamowych/', 'Od wizytówki po baner i folię na szybę.', 'ik-printer'], ['Szyldy i oklejanie', '/montaz-reklam-i-oklejanie/', 'Kasetony, witryny i samochody.', 'ik-storefront'], ['Opieka WordPress', '/pakiety-obsluga-wordpress/', 'Aktualizacje i zmiany w pakiecie.', 'ik-wrench']]);
global $wp_rewrite; $wp_rewrite->set_permalink_structure('/%postname%/'); flush_rewrite_rules();
$plugin->files_manager->clear_cache();
file_put_contents("$dir/result.json", json_encode(['errors' => $err, 'elementor' => ELEMENTOR_VERSION, 'wp' => get_bloginfo('version')]));
""")
steps = [{"step": "installPlugin", "pluginData": {"resource": "wordpress.org/plugins", "slug": "elementor"}},
         {"step": "installTheme", "themeData": {"resource": "wordpress.org/themes", "slug": "hello-elementor"}, "options": {"activate": True}}]
cmd = ["npx", "-y", "@wp-playground/cli@latest", "server", "--port=9400", "--mount=%s:/wordpress/import" % imp]
if "--zip" in sys.argv:
    shutil.copy(E / "mateo-wlacznik.zip", imp)
    steps.append({"step": "installPlugin", "pluginData": {"resource": "vfs", "path": "/wordpress/import/mateo-wlacznik.zip"}})
else:
    cmd.append("--mount=%s:/wordpress/wp-content/plugins/mateo-wlacznik" % (E / "mateo-wlacznik"))
    steps.append({"step": "activatePlugin", "pluginPath": "mateo-wlacznik/mateo-wlacznik.php"})
steps.append({"step": "runPHP", "code": "<?php require '/wordpress/import/import.php';"})
(work / "bp.json").write_text(json.dumps({"landingPage": "/", "steps": steps}))
cmd.append("--blueprint=%s" % (work / "bp.json"))
log = open(out / "playground.log", "w")
proc = subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
ok = False
for _ in range(200):
    time.sleep(2)
    if proc.poll() is not None: break
    if (imp / "result.json").exists():
        try: urllib.request.urlopen("http://127.0.0.1:9400/strona-glowna-wlacznik/", timeout=20); ok = True; break
        except Exception: pass
if ok: print((imp / "result.json").read_text(), flush=True)
else: print("Playground nie ruszył, zobacz", out / "playground.log")
if ok and "--serwuj" in sys.argv:
    try: proc.wait()
    except KeyboardInterrupt: pass
try: os.killpg(proc.pid, signal.SIGTERM)
except Exception: pass
sys.exit(0 if ok else 1)
