#!/usr/bin/env python3
"""Próba wdrożenia na kopii ustawień mateoreklama.pl (kit 12, opcje Elementora, „Overflow” z WPCode, stary nagłówek i stopka).
Klika „Zainstaluj” i „Cofnij” w panelu i sprawdza, czy stara podstrona wygląda co do piksela tak samo.
python3 test_wdrozenie.py WYNIKI KATALOG/elementor-pro [--serwuj]"""
import json, os, shutil, signal, subprocess, sys, tempfile, time, urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright
W = Path(__file__).resolve().parent; E = W.parent
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
t = Path(tempfile.mkdtemp(prefix="wlwd-")); (t / "mu").mkdir()
for f in (E / "proba/kit12-zywy.json", W / "wl-paczka.zip"): shutil.copy(f, t / f.name)
(t / "kod.php").write_text("<?php\n" + (W / "wpcode-instalator.txt").read_text())
(t / "mu/wl.php").write_text(r"""<?php
define('WL_KIT', (int) get_option('elementor_active_kit')); define('WL_GLOWNA', (int) get_option('page_on_front'));
add_action('plugins_loaded', function () { if (is_file('/wordpress/t/kod.php')) require_once '/wordpress/t/kod.php'; }, 99);
add_filter('hello_elementor_header_footer', '__return_false');
add_action('wp_head', function () { echo '<style>html, body {overflow-x: hidden;max-width: 100%;}</style>'; });
add_action('template_redirect', function () { if (!isset($_GET['wl_test'])) return; $m = get_option('wl_instalacja');
  if ($_GET['wl_test'] === 'publikuj') { wp_update_post(['ID' => $m['strona'], 'post_status' => 'publish']); }
  $kit = get_post_meta(WL_KIT, '_elementor_page_settings', true);
  header('Content-Type: application/json'); echo json_encode(['raport' => json_decode(get_option('wl_raport', '')), 'instalacja' => $m, 'url' => $m ? get_permalink($m['strona']) : '', 'kit' => md5(serialize($kit)), 'kit_kolory' => count($kit['custom_colors']), 'aktywny' => (int) get_option('elementor_active_kit'),
   'warunki' => get_option('elementor_pro_theme_builder_conditions'), 'media' => count(get_posts(['post_type' => 'attachment', 'post_status' => 'inherit', 'posts_per_page' => 200])), 'fonty' => get_option('elementor_fonts_manager_font_types')]); exit; });
""")
(t / "start.php").write_text(r"""<?php
require_once '/wordpress/wp-load.php'; wp_set_current_user(1);
foreach (['container','e_atomic_elements','e_classes','e_components','e_element_cache','e_font_icon_svg','e_opt_in_v4','e_optimized_markup','e_variables','nested-elements'] as $x) update_option('elementor_experiment-' . $x, 'active');
foreach (['elementor_disable_color_schemes' => 'yes', 'elementor_disable_typography_schemes' => 'yes', 'elementor_unfiltered_files_upload' => '1', 'elementor_element_cache_ttl' => '8760', 'elementor_lazy_load_background_images' => '1', 'elementor_optimized_image_loading' => '1', 'elementor_google_font' => '0'] as $k => $v) update_option($k, $v);
$kid = (int) get_option('elementor_active_kit'); $k = json_decode(file_get_contents('/wordpress/t/kit12-zywy.json'), true); unset($k['site_logo'], $k['site_favicon']);
update_post_meta($kid, '_elementor_page_settings', wp_slash($k)); \Elementor\Plugin::$instance->breakpoints->refresh(); 
global $wp_rewrite; $wp_rewrite->set_permalink_structure('/%postname%/'); flush_rewrite_rules();
$w = function ($id, $t, $s) { return ['id' => $id, 'elType' => 'widget', 'widgetType' => $t, 'settings' => $s, 'elements' => []]; };
$kon = function ($id, $s, $e) { return ['id' => $id, 'elType' => 'container', 'settings' => $s, 'elements' => $e]; };
$el = \Elementor\Plugin::$instance; $cm = \ElementorPro\Modules\ThemeBuilder\Module::instance()->get_conditions_manager();
$stara = $el->documents->create('wp-page', ['post_title' => 'Stara podstrona', 'post_name' => 'stara', 'post_status' => 'publish', 'post_type' => 'page']);
$stara->save(['settings' => ['template' => 'elementor_header_footer'], 'elements' => [$kon('aa000001', [], [$w('aa000002', 'heading', ['title' => 'Stary nagłówek', 'header_size' => 'h1', '__globals__' => ['title_color' => 'globals/colors?id=primary', 'typography_typography' => 'globals/typography?id=primary']]), $w('aa000003', 'heading', ['title' => 'Stary H2 bez ustawień']), $w('aa000004', 'text-editor', ['editor' => '<p>Zwykły tekst starej podstrony z <a href="#">linkiem</a>.</p>']), $w('aa000005', 'button', ['text' => 'Stary przycisk']), $w('aa000006', 'icon-box', ['title_text' => 'Usługa', 'description_text' => 'Opis'])])]]);
update_option('show_on_front', 'page'); update_option('page_on_front', $stara->get_main_id());
update_post_meta($stara->get_main_id(), '_yoast_wpseo_title', 'Tytuł ze starej');
foreach (['header' => 'STARY NAGŁÓWEK WITRYNY', 'footer' => 'STARA STOPKA WITRYNY'] as $typ => $x) { $d = $el->documents->create($typ, ['post_title' => $x, 'post_status' => 'publish']); $d->save(['elements' => [$kon($typ === 'header' ? 'bb000001' : 'bb000003', [], [$w($typ === 'header' ? 'bb000002' : 'bb000004', 'heading', ['title' => $x, 'header_size' => 'div'])])]]); $cm->save_conditions($d->get_main_id(), [['include', 'general']]); }
$u = wp_upload_dir(); copy('/wordpress/t/wl-paczka.zip', $u['path'] . '/wl-paczka.zip'); wp_insert_attachment(['post_mime_type' => 'application/zip', 'post_title' => 'wl-paczka', 'post_status' => 'inherit'], $u['path'] . '/wl-paczka.zip');
$el->files_manager->clear_cache(); file_put_contents('/wordpress/t/gotowe', get_bloginfo('version') . ' ' . ELEMENTOR_VERSION . ' ' . ELEMENTOR_PRO_VERSION);
""")
kroki = [{"step": "installPlugin", "pluginData": {"resource": "wordpress.org/plugins", "slug": "elementor"}}, {"step": "installTheme", "themeData": {"resource": "wordpress.org/themes", "slug": "hello-elementor"}, "options": {"activate": True}},
         {"step": "activatePlugin", "pluginPath": "elementor-pro/elementor-pro.php"}, {"step": "runPHP", "code": "<?php require '/wordpress/t/start.php';"}]
(t / "bp.json").write_text(json.dumps({"steps": kroki}))
B = "http://127.0.0.1:9400"
proc = subprocess.Popen(["npx", "-y", "@wp-playground/cli@latest", "server", "--port=9400", "--mount=%s:/wordpress/t" % t, "--mount=%s:/wordpress/wp-content/mu-plugins" % (t / "mu"),
    "--mount=%s:/wordpress/wp-content/plugins/elementor-pro" % Path(sys.argv[2]).resolve(), "--blueprint=%s" % (t / "bp.json")], stdout=open(out / "wdrozenie.log", "w"), stderr=subprocess.STDOUT, start_new_session=True)
def json_z(q): return json.loads(urllib.request.urlopen(B + "/stara/?wl_test=" + q, timeout=60).read())
bledy = []
def spr(n, ok, info=""):
    print("OK  " if ok else "BŁĄD", n, info, flush=True)
    if not ok: bledy.append(n)
try:
    for _ in range(150):
        time.sleep(2)
        if (t / "gotowe").exists():
            try: urllib.request.urlopen(B + "/stara/", timeout=30); break
            except Exception: pass
    print("wersje", (t / "gotowe").read_text())
    with sync_playwright() as p:
        br = p.chromium.launch(); g = br.new_page(viewport={"width": 1440, "height": 900}, reduced_motion="reduce"); a = br.new_page(viewport={"width": 1400, "height": 900})
        def zdj(n):
            o = []
            for w in (1440, 768, 390):
                g.set_viewport_size({"width": w, "height": 900}); g.goto(B + "/stara/"); g.wait_for_timeout(700); o.append(g.screenshot(path=str(out / ("stara-%s-%d.png" % (n, w))), full_page=True))
            return o
        s0 = json_z("stan"); z0 = zdj("przed")
        a.goto(B + "/wp-login.php"); a.fill("#user_login", "admin"); a.fill("#user_pass", "password"); a.click("#wp-submit"); a.wait_for_url("**/wp-admin/**", timeout=90000)
        def klik(tx): a.goto(B + "/wp-admin/index.php"); a.click("button:has-text('%s')" % tx, timeout=60000); a.wait_for_timeout(1000); a.wait_for_selector("text=Strona „Włącznik”", timeout=120000)
        klik("Zainstaluj szkic"); a.screenshot(path=str(out / "panel.png"))
        s1 = json_z("stan"); r = s1["raport"]; print(json.dumps(r, ensure_ascii=False)[:900])
        spr("instalacja", r["ok"]); spr("aktywny kit ten sam", s1["aktywny"] == s0["aktywny"]); spr("22 zdjęcia", s1["media"] - s0["media"] == 22); spr("3 fonty", len(s1["fonty"] or []) == 3)
        spr("stara podstrona bez zmian (3 szerokości)", zdj("po") == z0)
        if r["ok"]:
            a.goto(r["podglad"]); a.wait_for_timeout(1500)
            spr("podgląd szkicu: nowy nagłówek i stopka, bez starych", a.evaluate("!document.body.innerText.includes('STARY NAGŁÓWEK') && !document.body.innerText.includes('STARA STOPKA') && !!document.querySelector('.wl-hero') && document.querySelectorAll('h1').length===1"))
            kod = g.goto(s1["url"]).status; spr("szkic niewidoczny dla gościa", kod == 404 or "stara" in g.url, str(kod))
        if "--serwuj" not in sys.argv:
            klik("Cofnij"); s2 = json_z("stan")
            spr("cofnięcie", s2["raport"]["ok"] and s2["raport"]["kit_jak_w_kopii"]); spr("kit jak na początku", s2["kit"] == s0["kit"]); spr("warunki jak na początku", s2["warunki"] == s0["warunki"]); spr("media jak na początku", s2["media"] == s0["media"])
            spr("stara podstrona po cofnięciu", zdj("cofniete") == z0); klik("Zainstaluj szkic"); spr("ponowna instalacja", json_z("stan")["raport"]["ok"])
        else:
            x = json_z("publikuj"); print("OPUBLIKOWANO W TEŚCIE", x["url"], flush=True); (out / "gotowe.txt").write_text(x["url"]); proc.wait()
finally:
    try: os.killpg(proc.pid, signal.SIGTERM)
    except Exception: pass
print("BŁĘDY:", bledy or "brak"); sys.exit(1 if bledy else 0)
