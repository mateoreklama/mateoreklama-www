<?php
/**
 * Plugin Name: MATEO Włącznik
 * Description: Wygląd i ruch nowej strony głównej MATEOREKLAMA (nagłówek, hero, stopka). Działa tylko na stronie o adresie strona-glowna-wlacznik.
 * Version: 0.1.0
 * Author: MATEOREKLAMA
 * Requires PHP: 7.4
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

const MATEO_WL_STRONA      = 'strona-glowna-wlacznik';
const MATEO_WL_STRONY_HTML = 'https://odprojektudorealizacji.pl/'; // /strony-html/ nie istnieje w WordPressie.

/** Strony klientów w hero: zdjęcie komputer, zdjęcie telefon, adres, podpis, link. */
function mateo_wl_strony() {
	return array(
		array( 'r-rajskie-com-pl-d', 'r-rajskie-com-pl-m1', 'rajskie.com.pl', 'Rajskie Manu, restauracja', '/realizacja/strona-internetowa-rajskie-com-pl/' ),
		array( 'r-woodwik-pl-d', 'r-woodwik-pl-m1', 'woodwik.pl', 'WoodWik, sklep internetowy', '/realizacja/sklep-internetowy-woodwik-pl/' ),
		array( 'h-fizjopelmedic', 'r-fizjopelmedic-pl-m1', 'fizjopelmedic.pl', 'Fizjopelmedic, fizjoterapia', '/realizacja/strona-internetowa-fizjopelmedic-pl/' ),
	);
}

function mateo_wl_aktywna() {
	if ( is_page( MATEO_WL_STRONA ) ) {
		return true;
	}
	// Podgląd w edytorze: nasza strona albo szablon "Włącznik: ...".
	// phpcs:ignore WordPress.Security.NonceVerification.Recommended
	$id = isset( $_GET['elementor-preview'] ) ? absint( $_GET['elementor-preview'] ) : 0;
	if ( ! $id || ! current_user_can( 'edit_post', $id ) ) {
		return false;
	}
	$p = get_post( $id );
	return $p && ( MATEO_WL_STRONA === $p->post_name || ( 'elementor_library' === $p->post_type && 0 === strpos( $p->post_title, 'Włącznik' ) ) );
}

function mateo_wl_url( $plik ) {
	return plugins_url( $plik, __FILE__ );
}

function mateo_wl_wersja( $plik ) {
	return (string) filemtime( plugin_dir_path( __FILE__ ) . $plik );
}

add_action(
	'after_setup_theme',
	function () {
		register_nav_menus(
			array(
				'wl-glowne' => 'Włącznik: menu główne',
				'wl-oferta' => 'Włącznik: usługi w panelu Oferta',
			)
		);
	}
);

add_filter(
	'body_class',
	function ( $klasy ) {
		if ( mateo_wl_aktywna() ) {
			$klasy[] = 'wl';
		}
		return $klasy;
	}
);

add_action(
	'wp_enqueue_scripts',
	function () {
		if ( ! mateo_wl_aktywna() ) {
			return;
		}
		// Reset motywu Hello nie jest potrzebny na tej stronie.
		wp_dequeue_style( 'hello-elementor' );
		wp_dequeue_style( 'hello-elementor-theme-style' );
		wp_dequeue_style( 'hello-elementor-header-footer' );
		wp_enqueue_style( 'mateo-wlacznik', mateo_wl_url( 'css/wlacznik.css' ), array(), mateo_wl_wersja( 'css/wlacznik.css' ) );
		wp_enqueue_script(
			'mateo-wlacznik',
			mateo_wl_url( 'js/wlacznik.js' ),
			array(),
			mateo_wl_wersja( 'js/wlacznik.js' ),
			array(
				'strategy'  => 'defer',
				'in_footer' => false,
			)
		);
	},
	99
);

add_action(
	'elementor/preview/enqueue_styles',
	function () {
		if ( mateo_wl_aktywna() ) {
			wp_enqueue_style( 'mateo-wlacznik-edytor', mateo_wl_url( 'css/edytor.css' ), array(), mateo_wl_wersja( 'css/edytor.css' ) );
		}
	}
);

add_action(
	'wp_head',
	function () {
		if ( ! mateo_wl_aktywna() ) {
			return;
		}
		echo '<script>document.documentElement.classList.add("js")</script>' . "\n";
		foreach ( array( 'archivo-latin-wdth', 'familjen-latin-wght' ) as $font ) {
			printf( '<link rel="preload" href="%s" as="font" type="font/woff2" crossorigin>' . "\n", esc_url( mateo_wl_url( 'fonty/' . $font . '.woff2' ) ) );
		}
		printf(
			'<link rel="preload" as="image" type="image/webp" href="%s" imagesrcset="%s" imagesizes="(max-width: 960px) 165vw, 124vw" fetchpriority="high">' . "\n",
			esc_url( mateo_wl_url( 'img/k-noc-1600.webp' ) ),
			esc_attr( mateo_wl_srcset( 'k-noc' ) )
		);
	},
	2
);

// Motyw Hello dokłada własny link pomijania do #content; na tej stronie mamy swój.
add_filter(
	'hello_elementor_enable_skip_link',
	function ( $wlaczony ) {
		return mateo_wl_aktywna() ? false : $wlaczony;
	}
);

// Element <main> wokół treści (nagłówek i stopka z Theme Buildera zostają poza nim).
add_action(
	'elementor/page_templates/header-footer/before_content',
	function () {
		if ( mateo_wl_aktywna() && is_page() ) {
			echo '<main id="tresc">';
		}
	}
);
add_action(
	'elementor/page_templates/header-footer/after_content',
	function () {
		if ( mateo_wl_aktywna() && is_page() ) {
			echo '</main>';
		}
	},
	5
);

function mateo_wl_obrazy() {
	static $o = null;
	if ( null === $o ) {
		$o = json_decode( (string) file_get_contents( plugin_dir_path( __FILE__ ) . 'img/obrazy.json' ), true );
	}
	return $o;
}

function mateo_wl_srcset( $n ) {
	$set = array();
	foreach ( mateo_wl_obrazy()[ $n ]['ws'] as $w ) {
		$set[] = mateo_wl_url( 'img/' . $n . '-' . (int) $w . '.webp' ) . ' ' . (int) $w . 'w';
	}
	return implode( ', ', $set );
}

/** Ikona z katalogu ikony/ (tylko własne pliki wtyczki). */
function mateo_wl_ikona( $nazwa, $klasa = 'ik' ) {
	$plik = plugin_dir_path( __FILE__ ) . 'ikony/' . sanitize_file_name( $nazwa ) . '.svg';
	if ( ! is_readable( $plik ) ) {
		return '';
	}
	return str_replace( '<svg ', '<svg class="' . esc_attr( $klasa ) . '" aria-hidden="true" focusable="false" ', (string) file_get_contents( $plik ) );
}

/** Pozycje menu z lokalizacji albo null, gdy menu nie ustawiono. */
function mateo_wl_menu( $miejsce ) {
	$lok = get_nav_menu_locations();
	if ( empty( $lok[ $miejsce ] ) ) {
		return null;
	}
	$p = wp_get_nav_menu_items( $lok[ $miejsce ] );
	return $p ? $p : null;
}

function mateo_wl_pozycje() {
	$p = mateo_wl_menu( 'wl-glowne' );
	if ( $p ) {
		return array_map(
			function ( $x ) {
				return array( $x->title, $x->url );
			},
			$p
		);
	}
	return array(
		array( 'Oferta', home_url( '/oferta/' ) ),
		array( 'Realizacje', home_url( '/realizacje/' ) ),
		array( 'Cennik', home_url( '/cennik-projekty-graficzne/' ) ),
		array( 'O nas', home_url( '/o-nas/' ) ),
		array( 'Kontakt', home_url( '/kontakt/' ) ),
	);
}

function mateo_wl_uslugi() {
	$p = mateo_wl_menu( 'wl-oferta' );
	if ( $p ) {
		return array_map(
			function ( $x ) {
				$ik = 'browser';
				foreach ( (array) $x->classes as $k ) {
					if ( 0 === strpos( $k, 'ik-' ) ) {
						$ik = substr( $k, 3 );
					}
				}
				return array( $x->title, $x->url, $x->description, $ik );
			},
			$p
		);
	}
	return array(
		array( 'Strony WordPress', home_url( '/tworzenie-stron-internetowych/' ), 'Strony i sklepy, które sam zaktualizujesz.', 'browser' ),
		array( 'Strony HTML', MATEO_WL_STRONY_HTML, 'Strona bez wtyczek i aktualizacji.', 'code' ),
		array( 'Projekty graficzne', home_url( '/projekty-graficzne-materialow-reklamowych/' ), 'Logo, wizytówki, ulotki i menu.', 'pen-nib' ),
		array( 'Druk reklam', home_url( '/druk-materialow-reklamowych/' ), 'Od wizytówki po baner i folię na szybę.', 'printer' ),
		array( 'Szyldy i oklejanie', home_url( '/montaz-reklam-i-oklejanie/' ), 'Kasetony, witryny i samochody.', 'storefront' ),
		array( 'Opieka WordPress', home_url( '/pakiety-obsluga-wordpress/' ), 'Aktualizacje i zmiany w pakiecie.', 'wrench' ),
	);
}

add_shortcode(
	'wl_naglowek',
	function () {
		$tu = trailingslashit( (string) get_permalink() );
		$li = '';
		foreach ( mateo_wl_pozycje() as $poz ) {
			list( $nazwa, $url ) = $poz;
			$a = '<a class="mn-l" href="' . esc_url( $url ) . '"' . ( trailingslashit( $url ) === $tu ? ' aria-current="page"' : '' ) . '>' . esc_html( $nazwa ) . '</a>';
			if ( '/oferta/' !== trailingslashit( (string) wp_parse_url( $url, PHP_URL_PATH ) ) ) {
				$li .= '<li>' . $a . '</li>';
				continue;
			}
			$u = '';
			foreach ( mateo_wl_uslugi() as $x ) {
				$u .= '<li><a href="' . esc_url( $x[1] ) . '">' . mateo_wl_ikona( $x[3] ) . '<span><b>' . esc_html( $x[0] ) . '</b><small>' . esc_html( $x[2] ) . '</small></span></a></li>';
			}
			$li .= '<li class="mn-of">' . $a . '<button class="mn-dd" type="button" aria-expanded="false" aria-controls="mn-uslugi" aria-label="Pokaż listę usług"><i aria-hidden="true"></i></button><div class="mn-ro" id="mn-uslugi"><ul>' . $u . '</ul></div></li>';
		}
		$soc = '';
		foreach ( array(
			'Facebook'  => 'https://www.facebook.com/mateoreklama',
			'Instagram' => 'https://www.instagram.com/mateoreklama',
			'TikTok'    => 'https://www.tiktok.com/@mateoreklama',
		) as $n => $url ) {
			$soc .= '<a href="' . esc_url( $url ) . '" aria-label="' . esc_attr( $n ) . '">' . mateo_wl_ikona( strtolower( $n ) . '-logo' ) . '</a>';
		}
		return '<a class="skip-link" href="#tresc">Przejdź do treści</a><header class="site-header nag"><div class="wrapx">'
			. '<a class="marka" href="' . esc_url( home_url( '/' ) ) . '">MATEOREKLAMA</a>'
			. '<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav" aria-label="Otwórz menu"><span class="nav-toggle__bars" aria-hidden="true"></span></button>'
			. '<nav class="nav" id="nav" aria-label="Menu główne"><ul class="mn-list">' . $li . '</ul>'
			. '<div class="mn-st"><a class="mn-tel" href="tel:+48507513486">' . mateo_wl_ikona( 'phone' ) . '<span class="nowrap">+48&nbsp;507&nbsp;513&nbsp;486</span></a><div class="mn-soc">' . $soc . '</div></div></nav></div></header>';
	}
);

/** Zdjęcie sprzętu: bez src, wczytuje je wlacznik.js tuż przed pokazaniem. */
function mateo_wl_sprzet( $n, $sizes, $alt ) {
	$m = mateo_wl_obrazy()[ $n ];
	return '<img src="data:image/gif;base64,R0lGODlhAQABAAAAACw=" data-srcset="' . esc_attr( mateo_wl_srcset( $n ) ) . '" sizes="' . esc_attr( $sizes ) . '" width="' . (int) $m['w'] . '" height="' . (int) $m['h'] . '" alt="' . esc_attr( $alt ) . '" decoding="async">';
}

function mateo_wl_warstwa( $n, $klasa, $alt ) {
	return '<img' . ( $klasa ? ' class="' . esc_attr( $klasa ) . '" fetchpriority="low"' : ' fetchpriority="high"' )
		. ' src="' . esc_url( mateo_wl_url( 'img/' . $n . '-1600.webp' ) ) . '" srcset="' . esc_attr( mateo_wl_srcset( $n ) ) . '" sizes="(max-width: 960px) 165vw, 124vw" width="1600" height="1066" alt="' . esc_attr( $alt ) . '" decoding="async">';
}

add_shortcode(
	'wl_hero_scena',
	function () {
		$sp = '';
		foreach ( mateo_wl_strony() as $s ) {
			list( $desk, $mob, $adres, $podpis, $link ) = $s;
			$sp .= '<div class="sp-k" inert><div class="okno"><div class="okno-b" aria-hidden="true"><i></i><i></i><i></i><span>' . esc_html( $adres ) . '</span></div>' . mateo_wl_sprzet( $desk, '(max-width: 960px) 84vw, 42vw', "Strona $adres na komputerze" ) . '</div>'
				. '<div class="tel">' . mateo_wl_sprzet( $mob, '(max-width: 960px) 22vw, 11vw', "Strona $adres na telefonie" ) . '</div>'
				. '<p class="sp-p"><a class="sp-l" href="' . esc_url( home_url( $link ) ) . '">' . esc_html( $podpis ) . ' ' . mateo_wl_ikona( 'arrow-right' ) . '</a></p></div>';
		}
		$p = 'M403 437L915 475 920 760 403 743Z';
		return '<div class="noc">' . mateo_wl_warstwa( 'k-noc', '', 'Kaseton reklamowy na ścianie kamienicy nocą' )
			. '<img class="tlo" src="data:image/gif;base64,R0lGODlhAQABAAAAACw=" data-src="' . esc_url( mateo_wl_url( 'img/k-noc-tlo-480.webp' ) ) . '" width="480" height="320" alt="" decoding="async">'
			. mateo_wl_warstwa( 'k-swiatlo', 'sw', '' )
			. '<svg class="pan sw" viewBox="0 0 1600 1066" aria-hidden="true"><defs><radialGradient id="g" cx=".5" cy=".5" r=".75"><stop offset="0" class="g1"/><stop offset=".55" class="g2"/><stop offset="1" class="g3"/></radialGradient><filter id="bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="38"/></filter></defs>'
			. '<path d="' . $p . '" class="luna" filter="url(#bl)"/><path d="' . $p . '" fill="url(#g)"/><g class="napis" transform="matrix(1 .054 0 1 403 437)" text-anchor="middle"><text class="n1" x="257" y="178">WIDAĆ</text><text class="n2" x="257" y="240">Twoją firmę</text></g></svg>'
			. '</div><div class="cie"></div><div class="sp"><div class="lu" aria-hidden="true"></div>' . $sp . '</div>';
	}
);

add_shortcode(
	'wl_hero_przelacznik',
	function () {
		return '<div class="px"><div class="px-s" role="group" aria-label="Co pokazać"><button type="button" data-p="szyld" aria-pressed="true">Na ulicy</button><button type="button" data-p="www" aria-pressed="false">W internecie</button></div>'
			. '<button class="px-z" type="button" aria-label="Zatrzymaj zmianę">' . mateo_wl_ikona( 'pause', 'ik i-pauza' ) . mateo_wl_ikona( 'play', 'ik i-graj' ) . '</button></div>';
	}
);
