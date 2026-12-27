#!/usr/bin/env python3
"""Próbny WordPress: stary kit 12 jak na żywej stronie, potem kit-wlacznik.zip wgrany importerem Elementora.
python3 elementor/test.py KATALOG_WYNIKOW --pro KATALOG/elementor-pro [--serwuj] [--pelny]
  --pro     rozpakowany Elementor Pro (poza repo), wymagany
  --serwuj  zostawia serwer na http://127.0.0.1:9400 (strona: /strona-glowna-wlacznik/)
  --pelny   wgrywa kit-wlacznik-pelny.zip"""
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
$dir = '/wordpress/import'; $ids = []; $err = []; $plugin = \Elementor\Plugin::$instance;
// Stary kit 12 jak na żywej stronie (z proba/test_globalne.py).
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
require_once ABSPATH . 'wp-admin/includes/image.php';
// Serwer z plikami: adresy mateoreklama.pl/wp-content/uploads/wl(-fonty)/ podaje z dysku (na żywo pliki wgrywa się wcześniej).
add_filter('pre_http_request', function ($r, $a, $url) { if (!preg_match('~/uploads/wl/(.+)$~', $url, $m)) return $r; $f = '/wordpress/zdjecia/' . $m[1];
  return ['headers' => [], 'body' => is_file($f) ? file_get_contents($f) : '', 'response' => ['code' => is_file($f) ? 200 : 404, 'message' => ''], 'cookies' => [], 'filename' => null]; }, 10, 3);
update_option('elementor_unfiltered_files_upload', '1');
remove_all_filters('wp_update_attachment_metadata'); // simplexml w Playground wywraca PHP na SVG, na prawdziwym serwerze działa
$plugin->app = $plugin->app ?: new \Elementor\App\App();
$mod = $plugin->app->get_component('import-export-customization') ?: new \Elementor\App\Modules\ImportExportCustomization\Module();
copy("$dir/kit.zip", '/tmp/kit.zip');
try { $wynik = $mod->import_kit('/tmp/kit.zip', ['include' => ['templates', 'settings']]); } catch (\Throwable $e) { $wynik = []; $err[] = 'kit: ' . $e->getMessage(); }
$ids = $wynik['templates']['succeed'] ?? []; // klucze liczbowe importer przenumerowuje, więc szukamy po typie
foreach ($ids as $x) { $d = $plugin->documents->get($x); $ids[['header' => 9701, 'footer' => 9702, 'page' => 9703][$d->get_name()]] = $x; }
 foreach ($wynik['templates']['failed'] ?? [] as $n => $x) $err[] = "szablon $n: $x";
$nowy = (int) get_option('elementor_active_kit'); $po = get_post_meta($nowy, '_elementor_page_settings', true);
$zm = []; foreach ($old as $k => $v) if (!in_array($k, ['custom_colors', 'custom_typography']) && ($po[$k] ?? null) != $v) $zm[] = $k;
$kit_raport = ['stary' => $kid, 'nowy' => $nowy, 'zmienione_stare' => $zm, 'kolory' => count($po['custom_colors']), 'style' => count($po['custom_typography']), 'fonty' => count($wynik['site-settings']['custom-fonts'] ?? [])];
// Fonty z mateoreklama.pl podawane z próbnego serwera
// importer Pro nie nadaje fontom typu, na żywo robi to „Aktualizuj” w każdym foncie
foreach (get_posts(['post_type' => 'elementor_font', 'posts_per_page' => 20]) as $f) wp_set_object_terms($f->ID, 'custom', 'elementor_font_type');
foreach (get_posts(['post_type' => 'elementor_font', 'posts_per_page' => 20]) as $f) foreach (['elementor_font_files', 'elementor_font_face'] as $k)
  update_post_meta($f->ID, $k, map_deep(get_post_meta($f->ID, $k, true), function ($v) { return is_string($v) ? str_replace('https://mateoreklama.pl/wp-content', content_url(), $v) : $v; }));
apply_filters('elementor/fonts/additional_fonts', []); // na żywo robi to wejście do edytora
// Alty: importer Elementora ich nie przenosi, na żywo wpisuje się je w Bibliotece mediów.
$alty = []; $zb = function ($x) use (&$zb, &$alty) { if (!is_array($x)) return; if (!empty($x['url']) && !empty($x['alt'])) $alty[basename($x['url'])] = $x['alt']; foreach ($x as $y) $zb($y); };
$zb(json_decode(file_get_contents("$dir/strona-glowna.json"), true)); $zb(json_decode(file_get_contents("$dir/naglowek.json"), true));
$zal = get_posts(['post_type' => 'attachment', 'posts_per_page' => 200, 'post_status' => 'inherit']); $kit_raport['zdjecia'] = count($zal); $kit_raport['svg'] = count(array_filter($zal, function ($z) { return $z->post_mime_type === 'image/svg+xml'; })); $kit_raport['lista_fontow'] = get_option('elementor_fonts_manager_font_types');
foreach ($zal as $z) if (isset($alty[$z->post_title])) update_post_meta($z->ID, '_wp_attachment_image_alt', $alty[$z->post_title]);
$css = ''; $dane = json_decode(get_post_meta($ids[9703] ?? 0, '_elementor_data', true), true);
if (!$dane) $err[] = 'strona główna pusta po imporcie: ' . json_encode($ids) . ' ' . strlen(get_post_meta($ids[9703] ?? 0, '_elementor_data', true)) . ' ' . json_last_error_msg();
foreach ([9701, 9702] as $n) if (isset($ids[$n])) update_post_meta($ids[$n], '_elementor_conditions', ['include/general']);
if ($pro) \ElementorPro\Modules\ThemeBuilder\Module::instance()->get_conditions_manager()->get_cache()->regenerate();
$pid = wp_insert_post(['post_type' => 'page', 'post_status' => 'publish', 'post_title' => 'Strona główna Włącznik', 'post_name' => 'strona-glowna-wlacznik']);
foreach (['_elementor_edit_mode' => 'builder', '_elementor_template_type' => 'wp-page', '_elementor_version' => ELEMENTOR_VERSION, '_wp_page_template' => 'elementor_header_footer'] as $k => $v) update_post_meta($pid, $k, $v);
update_post_meta($pid, '_elementor_data', wp_slash(wp_json_encode($dane)));
$css .= "html{scrollbar-gutter:stable}body{margin:0}\n";
wp_mkdir_p(WPMU_PLUGIN_DIR);
file_put_contents(WPMU_PLUGIN_DIR . '/wl-test.php', '<?php add_filter("hello_elementor_header_footer", "__return_false");'
  . 'add_action("wp_head", function () { echo "<style>" . base64_decode("' . base64_encode($css) . '") . "</style>"; }, 999);');
global $wp_rewrite; $wp_rewrite->set_permalink_structure('/%postname%/'); flush_rewrite_rules();
update_option('elementor_unfiltered_files_upload', '1');
$plugin->files_manager->clear_cache();
file_put_contents("$dir/result.json", json_encode(['errors' => $err, 'kit' => $kit_raport, 'elementor' => ELEMENTOR_VERSION, 'pro' => $pro ? ELEMENTOR_PRO_VERSION : null, 'wp' => get_bloginfo('version')]));
""")
shutil.copy(E / ("kit-wlacznik-pelny.zip" if "--pelny" in sys.argv else "kit-wlacznik.zip"), imp / "kit.zip")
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
