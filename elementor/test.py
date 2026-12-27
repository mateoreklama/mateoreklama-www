#!/usr/bin/env python3
"""Próbny WordPress z szablonami (na bazie test_playground.py ze skilla wordpress-elementor).
python3 elementor/test.py KATALOG_WYNIKOW [--serwuj] [--pro KATALOG/elementor-pro]
  --pro     rozpakowany Elementor Pro (poza repo): prawdziwe mega menu, Custom CSS i Theme Builder
  Stary kit 12 + globalne.php + 3 szablony; Custom CSS, Custom Fonts i Theme Builder zasymulowane (bez Pro).
  Menu z Pro zastępuje atrapa.
  --serwuj  zostawia serwer na http://127.0.0.1:9400 (strona: /strona-glowna-wlacznik/)"""
import json, os, shutil, signal, subprocess, sys, tempfile, time, urllib.request
from pathlib import Path

E = Path(__file__).resolve().parent
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
work = Path(tempfile.mkdtemp(prefix="wlpg-")); imp = work / "import"; imp.mkdir()
for n in ["naglowek.json", "strona-glowna.json", "stopka.json"]: shutil.copy(E / n, imp / n)
(imp / "import.php").write_text(r"""<?php
require_once '/wordpress/wp-load.php';
wp_set_current_user(1);
$pro = defined('ELEMENTOR_PRO_VERSION');
$dir = '/wordpress/import'; $czesc = []; $ids = []; $err = []; $plugin = \Elementor\Plugin::$instance;
// Stary kit 12 jak na żywej stronie (z proba/test_globalne.py), potem globalne.php uruchomiony dwa razy.
$kid = (int) get_option('elementor_active_kit');
$ty = function ($id, $f, $s, $w, $ls) { return ['_id' => $id, 'title' => $id, 'typography_typography' => 'custom', 'typography_font_family' => $f, 'typography_font_size' => ['unit' => 'px', 'size' => $s], 'typography_font_weight' => $w, 'typography_letter_spacing' => ['unit' => 'px', 'size' => $ls]]; };
$old = ['system_colors' => [['_id' => 'primary', 'title' => 'P', 'color' => '#020202'], ['_id' => 'secondary', 'title' => 'S', 'color' => '#202020'], ['_id' => 'text', 'title' => 'T', 'color' => '#020202'], ['_id' => 'accent', 'title' => 'A', 'color' => '#F5F5F5']],
 'custom_colors' => [['_id' => '0dd3cd9', 'title' => 'b', 'color' => '#FFFFFF']],
 'system_typography' => [$ty('primary', 'MuseoModerno', 80, '900', -2), $ty('secondary', 'MuseoModerno', 50, '200', 0), $ty('text', 'Darker Grotesque', 23, '400', 0), $ty('accent', 'MuseoModerno', 35, '900', -2)],
 'custom_typography' => [$ty('4f3364e', 'Poppins', 18, '600', 0)],
 'h1_typography_typography' => 'custom', 'h1_typography_letter_spacing' => ['unit' => 'px', 'size' => -5], 'h1_typography_font_size' => ['unit' => 'px', 'size' => 80],
 'button_text_color' => '#FFFFFF', 'button_padding' => ['unit' => 'px', 'top' => '20', 'right' => '30', 'bottom' => '20', 'left' => '30', 'isLinked' => false], 'button_border_radius' => ['unit' => 'px', 'top' => '50', 'right' => '50', 'bottom' => '50', 'left' => '50', 'isLinked' => true],
 'image_border_radius' => ['unit' => 'px', 'top' => '3', 'right' => '3', 'bottom' => '3', 'left' => '3', 'isLinked' => true], 'space_between_widgets' => ['unit' => 'px', 'column' => '20', 'row' => '20', 'size' => 20, 'isLinked' => true]];
update_post_meta($kid, '_elementor_page_settings', $old);
require "$dir/globalne.php"; do_action('admin_init'); delete_option('wl_globalne_v1'); do_action('admin_init');
$po = get_post_meta($kid, '_elementor_page_settings', true);
$zm = []; foreach ($old as $k => $v) if (!in_array($k, ['custom_colors', 'custom_typography']) && $po[$k] != $v) $zm[] = $k;
$kit_raport = ['zmienione_stare' => $zm, 'kolory' => count($po['custom_colors']), 'style' => count($po['custom_typography'])];
require_once ABSPATH . 'wp-admin/includes/image.php';
$bib = []; $up = wp_upload_dir(); wp_mkdir_p($up['basedir'] . '/wl/ikony');
foreach (array_merge(glob('/wordpress/zdjecia/*.*'), glob('/wordpress/zdjecia/ikony/*.svg')) as $f) {
  $n = str_replace('/wordpress/zdjecia/', '', $f); $cel = $up['basedir'] . '/wl/' . $n; copy($f, $cel);
  $svg = substr($n, -4) === '.svg';
  $id = wp_insert_attachment(['post_mime_type' => $svg ? 'image/svg+xml' : 'image/webp', 'post_title' => basename($n), 'post_status' => 'inherit'], $cel);
  if (!$svg) wp_update_attachment_metadata($id, wp_generate_attachment_metadata($id, $cel));
  $bib[$n] = ['id' => $id, 'url' => wp_make_link_relative($up['baseurl'] . '/wl/' . $n)];
}
$podmien = function (&$x) use (&$podmien, $bib) { if (!is_array($x)) return;
  if (isset($x['url']) && is_string($x['url']) && preg_match('~/uploads/wl/(.+)$~', $x['url'], $m) && isset($bib[$m[1]])) { $x['id'] = $bib[$m[1]]['id']; $x['url'] = $bib[$m[1]]['url']; if (!empty($x['alt'])) update_post_meta($x['id'], '_wp_attachment_image_alt', $x['alt']); }
  foreach ($x as &$y) $podmien($y); };
$css = ''; $zbierz = function ($e) use (&$zbierz, &$css) { foreach ($e as $x) { if (!$pro && !empty($x['settings']['custom_css'])) $css .= str_replace('selector', '.elementor-element.elementor-element-' . $x['id'], $x['settings']['custom_css']) . "\n"; $zbierz($x['elements']); } };
// Bez Pro nie ma widżetu Menu: w teście w jego miejsce wchodzi ATRAPA (sam rząd linków), żeby nagłówek miał wysokość i tekst.
$atrapa = function ($e) use (&$atrapa) { foreach ($e as &$x) { if (($x['widgetType'] ?? '') === 'mega-menu') { $h = ''; foreach ($x['settings']['menu_items'] as $m) $h .= '<a href="' . $m['item_link']['url'] . '">' . $m['item_title'] . '</a>'; $x = ['id' => $x['id'], 'elType' => 'widget', 'widgetType' => 'html', 'settings' => ['_css_classes' => 'wl-menu', 'html' => '<nav class="wl-atrapa">' . $h . '</nav>'], 'elements' => []]; } else $x['elements'] = $atrapa($x['elements']); } return $e; };
foreach (['naglowek.json', 'strona-glowna.json', 'stopka.json'] as $n) {
  $tpl = json_decode(str_replace('https:\/\/mateoreklama.pl\/wp-content\/uploads\/wl\/', '\/wp-content\/uploads\/wl\/', str_replace('https://mateoreklama.pl/wp-content/uploads/wl/', '/wp-content/uploads/wl/', file_get_contents("$dir/$n"))), true);
  if (!$pro) $tpl['content'] = $atrapa($tpl['content']); $podmien($tpl['content']); $zbierz($tpl['content']);
  $typ = ['naglowek.json' => 'header', 'stopka.json' => 'footer'][$n] ?? 'page'; $tpl['type'] = $pro ? $typ : 'page';
  $res = $plugin->templates_manager->import_template(['fileName' => $n, 'fileData' => base64_encode(wp_json_encode($tpl))]);
  if (is_wp_error($res)) { $err[] = "$n: " . $res->get_error_message(); continue; }
  $data = json_decode(get_post_meta($res[0]['template_id'], '_elementor_data', true), true);
  if (!$data) { $err[] = "$n: pusty po imporcie"; continue; }
  $czy = substr_count(wp_json_encode($data), '"custom_css"'); $ma = substr_count(wp_json_encode($tpl['content']), '"custom_css"');
  if ($czy < $ma) $err[] = "$n: import zgubił custom_css ($czy z $ma)";
  // import Elementora zmienia ID i próbuje pobrać zdjęcia, więc do podglądu wstawiamy treść z pliku
  update_post_meta($res[0]['template_id'], '_elementor_data', wp_slash(wp_json_encode($tpl['content'])));
  $czesc[$n] = $tpl['content']; $ids[$n] = $res[0]['template_id'];
  if ($pro && $typ !== 'page') { update_post_meta($ids[$n], '_elementor_conditions', ['include/general']); wp_update_post(['ID' => $ids[$n], 'post_status' => 'publish']); }
}
if ($pro) \ElementorPro\Modules\ThemeBuilder\Module::instance()->get_conditions_manager()->get_cache()->regenerate();
$pid = wp_insert_post(['post_type' => 'page', 'post_status' => 'publish', 'post_title' => 'Strona główna Włącznik', 'post_name' => 'strona-glowna-wlacznik']);
foreach (['_elementor_edit_mode' => 'builder', '_elementor_template_type' => 'wp-page', '_elementor_version' => ELEMENTOR_VERSION, '_wp_page_template' => 'elementor_header_footer'] as $k => $v) update_post_meta($pid, $k, $v);
update_post_meta($pid, '_elementor_data', wp_slash(wp_json_encode($czesc['strona-glowna.json'])));
// Fonty zamiast Elementor > Custom Fonts (Pro)
foreach ([['WL Archivo Expanded', 800, 'archivo-expanded-800'], ['WL Archivo', 800, 'archivo-800'], ['WL Archivo', 700, 'archivo-700'], ['WL Familjen', 400, 'familjen-grotesk-400'], ['WL Familjen', 500, 'familjen-grotesk-500'], ['WL Familjen', 600, 'familjen-grotesk-600'], ['WL Familjen', 700, 'familjen-grotesk-700']] as $f)
  $css .= "@font-face{font-family:'{$f[0]}';font-weight:{$f[1]};font-display:swap;src:url(/wp-content/uploads/wl-fonty/{$f[2]}.woff2) format('woff2')}\n";
$css .= "html{scrollbar-gutter:stable}body{margin:0}.wl-atrapa{display:flex;gap:2rem}.wl-atrapa a{color:var(--e-global-color-wlbialy);text-decoration:none;font:600 17px/44px 'WL Familjen'}@media(max-width:1024px){.wl-atrapa{display:none}}\n";
wp_mkdir_p(WPMU_PLUGIN_DIR);
file_put_contents(WPMU_PLUGIN_DIR . '/wl-test.php', '<?php add_filter("hello_elementor_header_footer", "__return_false");'
  . 'add_action("wp_head", function () { echo "<style>" . base64_decode("' . base64_encode($css) . '") . "</style>"; }, 999);'
  . 'function wl_test_szablon($id) { if (is_page("strona-glowna-wlacznik")) echo \\Elementor\\Plugin::$instance->frontend->get_builder_content_for_display($id); }'
  . (defined('ELEMENTOR_PRO_VERSION') ? '' : 'add_action("elementor/page_templates/header-footer/before_content", function () { wl_test_szablon(' . (int) $ids['naglowek.json'] . '); }, 5);'
  . 'add_action("elementor/page_templates/header-footer/after_content", function () { wl_test_szablon(' . (int) $ids['stopka.json'] . '); }, 20);'));
global $wp_rewrite; $wp_rewrite->set_permalink_structure('/%postname%/'); flush_rewrite_rules();
update_option('elementor_unfiltered_files_upload', '1');
$plugin->files_manager->clear_cache();
file_put_contents("$dir/result.json", json_encode(['errors' => $err, 'kit' => $kit_raport, 'elementor' => ELEMENTOR_VERSION, 'pro' => $pro ? ELEMENTOR_PRO_VERSION : null, 'wp' => get_bloginfo('version')]));
""")
shutil.copy(E / "globalne.php", imp)
steps = [{"step": "installPlugin", "pluginData": {"resource": "wordpress.org/plugins", "slug": "elementor"}},
         {"step": "installTheme", "themeData": {"resource": "wordpress.org/themes", "slug": "hello-elementor"}, "options": {"activate": True}}]
cmd = ["npx", "-y", "@wp-playground/cli@latest", "server", "--port=9400", "--mount=%s:/wordpress/import" % imp]
cmd.append("--mount=%s:/wordpress/zdjecia" % (E / "zdjecia"))
cmd.append("--mount=%s:/wordpress/wp-content/uploads/wl-fonty" % (E / "fonty"))
if "--pro" in sys.argv:
    cmd.append("--mount=%s:/wordpress/wp-content/plugins/elementor-pro" % Path(sys.argv[sys.argv.index("--pro") + 1]).resolve())
    steps.append({"step": "activatePlugin", "pluginPath": "elementor-pro/elementor-pro.php"})
    steps.append({"step": "runPHP", "code": "<?php require '/wordpress/wp-load.php'; foreach (['container','nested-elements','mega-menu'] as $x) update_option('elementor_experiment-'.$x, 'active');"})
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
