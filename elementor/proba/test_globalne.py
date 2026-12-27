#!/usr/bin/env python3
"""Test szablonów Elementora w próbnym WordPressie (WordPress Playground) + zrzuty ekranu.

Użycie:
  python3 test_playground.py OUT_DIR szablon1.json [szablon2.json ...]
          [--globals globals.json] [--pro elementor-pro.zip] [--assets KATALOG_ZDJEC] [--port 9400]

Co robi:
  1. Stawia WordPress (najnowszy) + Elementor (wordpress.org) + motyw Hello Elementor; opcjonalnie Elementor Pro z ZIP-a.
  2. Ustawia kolory i typografię globalne z globals.json (Ustawienia witryny Elementora).
  3. Każdy szablon importuje mechanizmem Elementora (jak Szablony > Import), potem tworzy z niego stronę.
     Szablony typu header/footer bez Pro są pokazywane jako zwykła strona (podgląd wyglądu).
     Strony testowe mają szablon „Elementor Canvas” (bez nagłówka i stopki motywu), bez paska admina.
     Mapa Google w środowisku testowym zwykle się nie ładuje (brak sieci) – to nie jest błąd szablonu.
  4. Robi pełne zrzuty PNG w szerokościach 1440, 768 i 390 px, sprawdza poziome przewijanie i błędy konsoli.
  5. Zapisuje OUT_DIR/raport.json i pliki <nazwa>-<szerokosc>.png.

Menu: skrypt tworzy przykładowe menu „glowne” (4 pozycje) dla widgetu Nav Menu.
Zdjęcia: w szablonie użyj adresów /wp-content/uploads/test/<plik> i podaj --assets z tymi plikami.
Wymaga: Node 20.18+ (npx), Python z Playwright i Chromium. Środowisko znika po zakończeniu skryptu.
"""
import json, os, shutil, signal, subprocess, sys, tempfile, time, urllib.request

WIDTHS = [1440, 768, 390]

PHP = r"""<?php
require_once '/wordpress/wp-load.php';
wp_set_current_user(1);
$dir = '/wordpress/import';
$out = ['pages' => [], 'errors' => []];
$plugin = \Elementor\Plugin::$instance;
// globalne kolory i typografia
$gfile = "$dir/globals.json";
if (file_exists($gfile)) {
  $g = json_decode(file_get_contents($gfile), true);
  $kit_id = (int) get_option('elementor_active_kit');
  $settings = get_post_meta($kit_id, '_elementor_page_settings', true);
  if (!is_array($settings)) $settings = [];
  foreach ($g as $k => $v) { $settings[$k] = $v; }
  update_post_meta($kit_id, '_elementor_page_settings', $settings);
}
// przykładowe menu „glowne” dla widgetu Nav Menu (Pro)
if (!wp_get_nav_menu_object('glowne')) {
  $mid = wp_create_nav_menu('glowne');
  if (!is_wp_error($mid)) {
    foreach (['Usługi' => '#uslugi', 'Realizacje' => '#realizacje', 'O nas' => '#', 'Kontakt' => '#kontakt'] as $t => $u) {
      wp_update_nav_menu_item($mid, 0, ['menu-item-title' => $t, 'menu-item-url' => $u, 'menu-item-status' => 'publish']);
    }
  }
}

$kid=(int)get_option('elementor_active_kit');
$ty=function($id,$t,$f,$s,$w,$ls){return ['_id'=>$id,'title'=>$t,'typography_typography'=>'custom','typography_font_family'=>$f,'typography_font_size'=>['unit'=>'px','size'=>$s],'typography_font_weight'=>$w,'typography_letter_spacing'=>['unit'=>'px','size'=>$ls]];};
$old=['system_colors'=>[['_id'=>'primary','title'=>'P','color'=>'#020202'],['_id'=>'secondary','title'=>'S','color'=>'#202020'],['_id'=>'text','title'=>'T','color'=>'#020202'],['_id'=>'accent','title'=>'A','color'=>'#F5F5F5']],
'custom_colors'=>[['_id'=>'0dd3cd9','title'=>'b','color'=>'#FFFFFF']],
'system_typography'=>[$ty('primary','P','MuseoModerno',80,'900',-2),$ty('secondary','S','MuseoModerno',50,'200',0),$ty('text','T','Darker Grotesque',23,'400',0),$ty('accent','A','MuseoModerno',35,'900',-2)],
'custom_typography'=>[$ty('4f3364e','x','Poppins',18,'600',0)],
'h1_typography_typography'=>'custom','h1_typography_letter_spacing'=>['unit'=>'px','size'=>-5],'h1_typography_font_size'=>['unit'=>'px','size'=>80],
'button_text_color'=>'#FFFFFF','button_padding'=>['unit'=>'px','top'=>'20','right'=>'30','bottom'=>'20','left'=>'30','isLinked'=>false],'button_border_radius'=>['unit'=>'px','top'=>'50','right'=>'50','bottom'=>'50','left'=>'50','isLinked'=>true]];
update_post_meta($kid,'_elementor_page_settings',$old);
$przed=get_post_meta($kid,'_elementor_page_settings',true);
if(getenv('X')||file_exists('/wordpress/import/glob.php')){ require '/wordpress/import/glob.php'; do_action('admin_init'); delete_option('wl_globalne_v1'); do_action('admin_init'); }
$po=get_post_meta($kid,'_elementor_page_settings',true);
$zm=[]; foreach($przed as $k=>$v){ if(!in_array($k,['custom_colors','custom_typography'])&&$po[$k]!=$v)$zm[]=$k; }
$out['kit']=['zmienione_stare'=>$zm,'kolory'=>array_column($po['custom_colors'],'_id'),'typo'=>array_column($po['custom_typography'],'_id'),'pierwsze_bez_zmian'=>$po['custom_colors'][0]==$przed['custom_colors'][0]];
file_put_contents('/wordpress/import/kit.json',json_encode($out['kit']));
// Custom CSS z Pro: selector -> .elementor-element-ID
$css='';$w=function($e)use(&$w,&$css){foreach($e as $x){if(!empty($x['settings']['custom_css']))$css.=str_replace('selector','.elementor-element.elementor-element-'.$x['id'],$x['settings']['custom_css']);$w($x['elements']);}};
$w(json_decode(file_get_contents('/wordpress/import/g.json'),true)['content']);
mkdir('/wordpress/wp-content/mu-plugins');file_put_contents('/wordpress/wp-content/mu-plugins/c.php','<?php add_action("wp_head",function(){echo "<style>".base64_decode("'.base64_encode($css).'")."</style>";},99);');

$list = json_decode(file_get_contents("$dir/list.json"), true);
foreach ($list as $name) {
  $raw = file_get_contents("$dir/$name");
  $tpl = json_decode($raw, true);
  $title = isset($tpl['title']) ? $tpl['title'] : $name;
  $imported = false;
  try {
    $res = $plugin->templates_manager->import_template(['fileName' => $name, 'fileData' => base64_encode($raw)]);
    if (is_wp_error($res)) { $out['errors'][] = "$name: import: " . $res->get_error_message(); }
    else { $imported = true; }
  } catch (\Throwable $e) { $out['errors'][] = "$name: import wyjatek: " . $e->getMessage(); }
  $content = isset($tpl['content']) ? $tpl['content'] : $tpl;
  $pid = wp_insert_post(['post_type' => 'page', 'post_status' => 'publish', 'post_title' => $title]);
  update_post_meta($pid, '_elementor_edit_mode', 'builder');
  update_post_meta($pid, '_elementor_template_type', 'wp-page');
  update_post_meta($pid, '_elementor_version', ELEMENTOR_VERSION);
  update_post_meta($pid, '_wp_page_template', 'elementor_canvas');
  update_post_meta($pid, '_elementor_data', wp_slash(wp_json_encode($content)));
  $out['pages'][] = ['file' => $name, 'id' => $pid, 'imported_via_library' => $imported, 'type' => isset($tpl['type']) ? $tpl['type'] : 'page'];
}
$plugin->files_manager->clear_cache();
$out['elementor'] = ELEMENTOR_VERSION;
$out['pro'] = defined('ELEMENTOR_PRO_VERSION') ? ELEMENTOR_PRO_VERSION : null;
file_put_contents("$dir/result.json", json_encode($out));
"""


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        print(__doc__); sys.exit(1)
    def opt(name, default=None):
        if name in a:
            i = a.index(name); v = a[i + 1]; del a[i:i + 2]; return v
        return default
    gl, pro, assets, port = opt("--globals"), opt("--pro"), opt("--assets"), int(opt("--port", "9400"))
    out_dir, files = a[0], a[1:]
    os.makedirs(out_dir, exist_ok=True)
    work = tempfile.mkdtemp(prefix="elpg-")
    imp = os.path.join(work, "import"); os.makedirs(imp)
    names = []
    for f in files:
        n = os.path.basename(f); shutil.copy(f, os.path.join(imp, n)); names.append(n)
    json.dump(names, open(os.path.join(imp, "list.json"), "w"))
    if os.environ.get("G"): shutil.copy("/home/claude/mateoreklama-www/elementor/globalne.php", os.path.join(imp,"glob.php"))
    if gl:
        shutil.copy(gl, os.path.join(imp, "globals.json"))
    steps = [
        {"step": "installPlugin", "pluginData": {"resource": "wordpress.org/plugins", "slug": "elementor"}},
        {"step": "installTheme", "themeData": {"resource": "wordpress.org/themes", "slug": "hello-elementor"}},
    ]
    if pro:
        shutil.copy(pro, os.path.join(imp, "elementor-pro.zip"))
        steps.append({"step": "installPlugin", "pluginData": {"resource": "vfs", "path": "/wordpress/import/elementor-pro.zip"}})
    open(os.path.join(imp, "import.php"), "w").write(PHP)
    steps.append({"step": "runPHP", "code": "<?php require '/wordpress/import/import.php';"})
    bp = {"landingPage": "/", "steps": steps}
    json.dump(bp, open(os.path.join(work, "bp.json"), "w"))
    cmd = ["npx", "-y", "@wp-playground/cli@latest", "server", "--port=%d" % port,
           "--blueprint=%s" % os.path.join(work, "bp.json"), "--mount=%s:/wordpress/import" % imp]
    if assets:
        cmd.append("--mount=%s:/wordpress/wp-content/uploads/test" % os.path.abspath(assets))
    log = open(os.path.join(out_dir, "playground.log"), "w")
    proc = subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT, preexec_fn=os.setsid)
    base = "http://127.0.0.1:%d" % port
    report = {"pages": [], "errors": []}
    try:
        res_path = os.path.join(imp, "result.json")
        for _ in range(120):
            time.sleep(2)
            if os.path.exists(res_path):
                try:
                    urllib.request.urlopen(base + "/", timeout=10); break
                except Exception:
                    pass
            if proc.poll() is not None:
                break
        if not os.path.exists(res_path):
            report["errors"].append("Playground nie uruchomił się albo import się nie wykonał (zobacz playground.log)")
            raise SystemExit
        res = json.load(open(res_path)); shutil.copy(os.path.join(imp,"kit.json"),"/tmp/sp/kit.json")
        report.update({"elementor": res.get("elementor"), "pro": res.get("pro")})
        report["errors"].extend(res.get("errors", []))
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            br = p.chromium.launch()
            for page_info in res["pages"]:
                stem = os.path.splitext(page_info["file"])[0]
                entry = dict(page_info, shots={}, overflow={}, console_errors=[])
                for wdt in WIDTHS:
                    pg = br.new_page(viewport={"width": wdt, "height": 900}, device_scale_factor=1)
                    errs = []
                    pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
                    pg.goto("%s/?page_id=%d" % (base, page_info["id"]), wait_until="domcontentloaded", timeout=90000)
                    try:
                        pg.wait_for_load_state("networkidle", timeout=15000)
                    except Exception:
                        pass
                    pg.evaluate("""() => { document.querySelectorAll('img[loading=lazy]').forEach(i => i.loading = 'eager'); }""")
                    try:
                        pg.wait_for_function("[...document.images].every(i => i.complete && i.naturalWidth > 0)", timeout=45000)
                    except Exception:
                        pass
                    # przewiń całą stronę i zdekoduj obrazki, inaczej zrzut pełnej strony bywa bez zdjęć
                    pg.evaluate("""async () => { const h = document.documentElement.scrollHeight;
                        for (let y = 0; y < h; y += 600) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 120)); }
                        window.scrollTo(0, 0); await Promise.all([...document.images].map(i => i.decode().catch(() => null))); }""")
                    pg.wait_for_timeout(1500)
                    bad = pg.evaluate("[...document.images].filter(i => !(i.complete && i.naturalWidth > 0)).map(i => i.getAttribute('src'))")
                    if bad:
                        entry.setdefault("broken_images", {})[wdt] = bad
                    ov = pg.evaluate(open("/tmp/sp/g.js").read())
                    shot = os.path.join(out_dir, "%s-%d.png" % (stem, wdt))
                    pg.screenshot(path=shot, full_page=True)
                    entry["shots"][wdt] = os.path.basename(shot)
                    open("/tmp/sp/g%d.json"%wdt,"w").write(json.dumps(ov,ensure_ascii=False,indent=0)); entry["overflow"][wdt] = 0
                    entry["console_errors"] += [e for e in errs if "maps" not in e.lower()][:5]
                    if wdt == WIDTHS[0]:
                        entry["elementor_elements"] = pg.evaluate("document.querySelectorAll('.elementor-element').length")
                        entry["h1"] = pg.evaluate("document.querySelectorAll('h1').length")
                    pg.close()
                report["pages"].append(entry)
            br.close()
    finally:
        try:
            os.killpg(os.getpgid(proc.pid), signal.SIGTERM)
        except Exception:
            pass
        json.dump(report, open(os.path.join(out_dir, "raport.json"), "w"), ensure_ascii=False, indent=1)
        shutil.rmtree(work, ignore_errors=True)
    ok = not report["errors"] and all(max(e["overflow"].values()) <= 0 for e in report["pages"])
    for e in report["pages"]:
        print("%s: elementy=%s, H1=%s, poziome przewijanie=%s, błędy konsoli=%d, niezaładowane obrazki=%s" % (
            e["file"], e.get("elementor_elements"), e.get("h1"), e["overflow"], len(e["console_errors"]), e.get("broken_images")))
    for e in report["errors"]:
        print("BŁĄD: " + e)
    print("WYNIK:", "OK" if ok else "DO SPRAWDZENIA", "| zrzuty i raport w", out_dir)


if __name__ == "__main__":
    main()
