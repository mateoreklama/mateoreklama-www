<?php
/**
 * MATEOREKLAMA: instalator strony „Włącznik” (WPCode, PHP, tylko panel admina). Po wdrożeniu wyłączyć.
 * Dopisuje do obecnego kitu kolory i style „WŁ”, dodaje 3 fonty, zdjęcia, nagłówek i stopkę tylko dla nowej strony oraz jej szkic.
 * Nie zmienia istniejących kolorów, stylów, szablonów ani stron. „Cofnij” usuwa wyłącznie to, co sam dodał.
 */
defined( 'ABSPATH' ) || exit;
defined( 'WL_KIT' ) || define( 'WL_KIT', 12 );
defined( 'WL_GLOWNA' ) || define( 'WL_GLOWNA', 3583 );
defined( 'WL_SHA' ) || define( 'WL_SHA', '__SHA__' );

if ( ! function_exists( 'wl_instaluj' ) ) {

	function wl_kit_ustawienia() {
		$u = get_post_meta( WL_KIT, '_elementor_page_settings', true );
		return is_array( $u ) ? $u : array();
	}

	/** Ustawienia kitu bez pozycji „wl…”: przed i po muszą być identyczne. */
	function wl_kit_bez_wl( $u ) {
		foreach ( array( 'custom_colors', 'custom_typography' ) as $k ) {
			$u[ $k ] = array_values( array_filter( $u[ $k ] ?? array(), function ( $x ) {
				return 0 !== strpos( $x['_id'] ?? '', 'wl' );
			} ) );
		}
		return $u;
	}

	function wl_kit_zapisz( $u ) {
		update_post_meta( WL_KIT, '_elementor_page_settings', wp_slash( $u ) );
		\Elementor\Core\Files\CSS\Post::create( WL_KIT )->update();
	}

	/** Warunki wyświetlania cudzych szablonów, do kontroli przed i po. */
	function wl_cudze_warunki( $moje ) {
		$w = array();
		foreach ( (array) get_option( 'elementor_pro_theme_builder_conditions', array() ) as $miejsce => $lista ) {
			foreach ( (array) $lista as $id => $war ) {
				if ( ! in_array( (int) $id, $moje, true ) ) {
					$w[ $miejsce ][ $id ] = $war;
				}
			}
		}
		foreach ( $w as &$lista ) {
			ksort( $lista );
		}
		ksort( $w );
		return $w;
	}

	function wl_sprawdz() {
		$b = array();
		if ( ! defined( 'ELEMENTOR_VERSION' ) || ! defined( 'ELEMENTOR_PRO_VERSION' ) ) {
			return array( 'Elementor lub Elementor Pro jest wyłączony.' );
		}
		if ( 0 !== strpos( ELEMENTOR_VERSION, '4.4.' ) ) {
			$b[] = 'Elementor ma wersję ' . ELEMENTOR_VERSION . ', sprawdzone na 4.4.4.';
		}
		if ( WL_KIT !== (int) get_option( 'elementor_active_kit' ) ) {
			$b[] = 'Aktywny kit to nie ' . WL_KIT . '.';
		}
		foreach ( array( 'container', 'nested-elements', 'mega-menu' ) as $e ) {
			if ( ! \Elementor\Plugin::$instance->experiments->is_feature_active( $e ) ) {
				$b[] = 'W Elementorze wyłączona jest funkcja: ' . $e . '.';
			}
		}
		if ( get_option( 'wl_instalacja' ) ) {
			$b[] = 'Już zainstalowane. Najpierw „Cofnij”.';
		}
		if ( array_intersect( array( 'WL Archivo', 'WL Archivo Expanded', 'WL Familjen' ), wp_list_pluck( get_posts( array( 'post_type' => 'elementor_font', 'posts_per_page' => 100 ) ), 'post_title' ) ) ) {
			$b[] = 'Fonty „WL” są już dodane ręcznie. Usuń je w Elementor > Custom Fonts.';
		}
		if ( wl_kit_bez_wl( wl_kit_ustawienia() ) !== wl_kit_ustawienia() ) {
			$b[] = 'W kicie są już pozycje „WŁ”.';
		}
		return $b;
	}

	/** Paczka wgrana w Media; suma kontrolna pilnuje, że to właściwy plik. */
	function wl_paczka() {
		foreach ( get_posts( array( 'post_type' => 'attachment', 'post_status' => 'inherit', 'post_mime_type' => 'application/zip', 'posts_per_page' => 20 ) ) as $z ) {
			$p = get_attached_file( $z->ID );
			if ( $p && is_file( $p ) && hash_equals( WL_SHA, hash_file( 'sha256', $p ) ) ) {
				return $p;
			}
		}
		return '';
	}

	function wl_instaluj() {
		$bledy = wl_sprawdz();
		$zip   = wl_paczka();
		if ( ! $zip ) {
			$bledy[] = 'Nie widzę w Media właściwego pliku wl-paczka.zip.';
		}
		if ( $bledy ) {
			return array( 'ok' => false, 'bledy' => $bledy );
		}
		require_once ABSPATH . 'wp-admin/includes/file.php';
		require_once ABSPATH . 'wp-admin/includes/image.php';
		WP_Filesystem();
		$up  = wp_upload_dir();
		$kat = $up['basedir'] . '/wl';
		$moje = array( 'zalaczniki' => array(), 'fonty' => array(), 'szablony' => array(), 'strona' => 0 );
		$kit0 = wl_kit_ustawienia();
		$war0 = wl_cudze_warunki( array() );
		update_option( 'wl_kopia', array( 'kit' => $kit0, 'warunki' => $war0, 'czas' => current_time( 'mysql' ) ), false );
		update_option( 'wl_instalacja', $moje, false );
		try {
			$w = unzip_file( $zip, $kat );
			if ( is_wp_error( $w ) ) {
				throw new Exception( 'Rozpakowanie: ' . $w->get_error_message() );
			}
			$dane = json_decode( file_get_contents( $kat . '/dane.json' ), true );
			if ( ! $dane ) {
				throw new Exception( 'Nie można odczytać dane.json.' );
			}

			// Zdjęcia i ikony do Biblioteki mediów, z altami.
			$mapa = array();
			foreach ( $dane['zdjecia'] as $plik => $alt ) {
				$cel = wp_unique_filename( $up['path'], basename( $plik ) );
				if ( ! copy( $kat . '/zdjecia/' . $plik, $up['path'] . '/' . $cel ) ) {
					throw new Exception( 'Zdjęcie: ' . $plik );
				}
				$svg = 'svg' === pathinfo( $cel, PATHINFO_EXTENSION );
				$id  = wp_insert_attachment( array( 'post_mime_type' => $svg ? 'image/svg+xml' : 'image/webp', 'post_title' => pathinfo( $cel, PATHINFO_FILENAME ), 'post_status' => 'inherit', 'guid' => $up['url'] . '/' . $cel ), $up['path'] . '/' . $cel, 0, true );
				if ( is_wp_error( $id ) ) {
					throw new Exception( 'Zdjęcie: ' . $plik );
				}
				$moje['zalaczniki'][] = $id;
				update_option( 'wl_instalacja', $moje, false );
				if ( ! $svg ) {
					wp_update_attachment_metadata( $id, wp_generate_attachment_metadata( $id, $up['path'] . '/' . $cel ) );
				}
				if ( $alt ) {
					update_post_meta( $id, '_wp_attachment_image_alt', $alt );
				}
				$mapa[ basename( $plik ) ] = array( 'id' => $id, 'url' => wp_get_attachment_url( $id ) );
			}
			$podmien = function ( $x ) use ( &$podmien, $mapa ) {
				if ( ! is_array( $x ) ) {
					return $x;
				}
				$n = isset( $x['url'] ) && is_string( $x['url'] ) && false !== strpos( $x['url'], '/uploads/wl/' ) ? basename( $x['url'] ) : '';
				if ( $n ) {
					if ( empty( $mapa[ $n ] ) ) {
						throw new Exception( 'Brak zdjęcia ' . $n );
					}
					$x = array_merge( $x, $mapa[ $n ] );
				}
				return array_map( $podmien, $x );
			};

			// Fonty jako Custom Fonts Elementora.
			foreach ( $dane['fonty'] as $nazwa => $wagi ) {
				$pliki = array();
				$css   = '';
				foreach ( $wagi as $waga => $plik ) {
					$url     = $up['baseurl'] . '/wl/fonty/' . $plik;
					$pliki[] = array( 'font_type' => 'static', 'font_weight' => (string) $waga, 'font_style' => 'normal', 'woff2' => array( 'id' => '', 'url' => $url ) );
					$css    .= "@font-face{font-family:'" . $nazwa . "';font-style:normal;font-weight:" . (int) $waga . ";font-display:swap;src:url('" . esc_url_raw( $url ) . "') format('woff2')}\n";
				}
				$id = wp_insert_post( array( 'post_type' => 'elementor_font', 'post_status' => 'publish', 'post_title' => $nazwa ) );
				if ( ! $id ) {
					throw new Exception( 'Font: ' . $nazwa );
				}
				$moje['fonty'][] = $id;
				update_option( 'wl_instalacja', $moje, false );
				update_post_meta( $id, 'elementor_font_files', $pliki );
				update_post_meta( $id, 'elementor_font_face', $css );
				wp_set_object_terms( $id, 'custom', 'elementor_font_type' );
			}
			wl_odswiez_fonty();

			// Kolory i style „WŁ” na końcu list obecnego kitu.
			$kit = $kit0;
			foreach ( array( 'custom_colors', 'custom_typography' ) as $k ) {
				$kit[ $k ] = array_merge( $kit[ $k ] ?? array(), $dane['globalne'][ $k ] );
			}
			wl_kit_zapisz( $kit );

			// Szkic strony: noindex, SEO jak na obecnej głównej.
			$el = \Elementor\Plugin::$instance;
			$pid = wp_insert_post( array( 'post_type' => 'page', 'post_status' => 'draft', 'post_title' => 'Strona główna Włącznik', 'post_name' => 'strona-glowna-wlacznik', 'meta_input' => array( '_wp_page_template' => 'elementor_header_footer', '_elementor_edit_mode' => 'builder', '_elementor_template_type' => 'wp-page', '_yoast_wpseo_meta-robots-noindex' => '1' ) ) );
			if ( ! $pid ) {
				throw new Exception( 'Nie powstał szkic strony.' );
			}
			$moje['strona'] = $pid;
			update_option( 'wl_instalacja', $moje, false );
			foreach ( array( '_yoast_wpseo_title', '_yoast_wpseo_metadesc' ) as $k ) {
				update_post_meta( $pid, $k, wp_slash( get_post_meta( WL_GLOWNA, $k, true ) ) );
			}
			$dok = $el->documents->get( $pid, false );
			// Fragment WPCode „Overflow” (body overflow-x:hidden) psuje przypięte realizacje, więc wyjątek tylko na tej stronie. Miejsce na pasek przewijania jak w wersji HTML.
			$ok = $dok && $dok->save( array( 'elements' => $podmien( $dane['strona'] ), 'settings' => array( 'template' => 'elementor_header_footer', 'custom_css' => 'body.page-id-' . $pid . '{overflow:visible}html:has(body.page-id-' . $pid . '){scrollbar-gutter:stable}' ) ) );
			if ( ! $ok ) {
				throw new Exception( 'Elementor nie zapisał strony.' );
			}

			// Nagłówek i stopka tylko dla tej strony.
			$cm = \ElementorPro\Modules\ThemeBuilder\Module::instance()->get_conditions_manager();
			foreach ( array( 'header' => 'Nagłówek Włącznik', 'footer' => 'Stopka Włącznik' ) as $typ => $tytul ) {
				$d = $el->documents->create( $typ, array( 'post_title' => $tytul, 'post_status' => 'publish' ) );
				if ( is_wp_error( $d ) ) {
					throw new Exception( $tytul . ': ' . $d->get_error_message() );
				}
				$moje['szablony'][] = $d->get_main_id();
				update_option( 'wl_instalacja', $moje, false );
				if ( ! $d->save( array( 'elements' => $podmien( $dane[ $typ ] ) ) ) ) {
					throw new Exception( 'Elementor nie zapisał: ' . $tytul );
				}
				$cm->save_conditions( $d->get_main_id(), array( array( 'include', 'singular', 'page', (string) $pid ) ) );
			}

			// Kontrola: stare ustawienia i warunki co do znaku jak przed instalacją.
			if ( wl_kit_bez_wl( wl_kit_ustawienia() ) !== $kit0 ) {
				throw new Exception( 'Stare ustawienia kitu różnią się od kopii.' );
			}
			if ( wl_cudze_warunki( $moje['szablony'] ) !== $war0 ) {
				throw new Exception( 'Zmieniły się warunki innych szablonów.' );
			}
		} catch ( \Throwable $e ) {
			wl_cofnij();
			return array( 'ok' => false, 'bledy' => array( $e->getMessage() . ' Wszystko cofnięte.' ) );
		}
		return array( 'ok' => true, 'bledy' => array(), 'dodane' => $moje, 'kolory' => count( $dane['globalne']['custom_colors'] ), 'style' => count( $dane['globalne']['custom_typography'] ), 'stare_ustawienia' => 'bez zmian', 'stare_warunki' => 'bez zmian', 'podglad' => get_preview_post_link( $pid ), 'edycja' => admin_url( 'post.php?post=' . $pid . '&action=elementor' ) );
	}

	function wl_odswiez_fonty() {
		delete_option( 'elementor_fonts_manager_fonts' );
		delete_option( 'elementor_fonts_manager_font_types' );
		apply_filters( 'elementor/fonts/additional_fonts', array() );
	}

	/** Usuwa tylko elementy z listy wl_instalacja i pozycje „wl…” z kitu. Późniejsze zmiany w kicie zostają. */
	function wl_cofnij() {
		$m = get_option( 'wl_instalacja' );
		if ( ! $m ) {
			return array( 'ok' => false, 'bledy' => array( 'Nie ma czego cofać.' ) );
		}
		if ( $m['strona'] && in_array( $m['strona'], array( WL_GLOWNA, (int) get_option( 'page_on_front' ) ), true ) ) {
			return array( 'ok' => false, 'bledy' => array( 'Nowa strona jest już stroną główną. Najpierw przywróć starą w Ustawienia > Czytanie.' ) );
		}
		foreach ( $m['szablony'] as $id ) {
			wp_delete_post( $id, true );
		}
		if ( $m['strona'] ) {
			wp_delete_post( $m['strona'], true );
		}
		foreach ( $m['fonty'] as $id ) {
			wp_delete_post( $id, true );
		}
		foreach ( $m['zalaczniki'] as $id ) {
			wp_delete_attachment( $id, true );
		}
		$u = wl_kit_ustawienia();
		if ( wl_kit_bez_wl( $u ) !== $u ) {
			wl_kit_zapisz( wl_kit_bez_wl( $u ) );
		}
		wl_odswiez_fonty();
		\ElementorPro\Modules\ThemeBuilder\Module::instance()->get_conditions_manager()->get_cache()->regenerate();
		require_once ABSPATH . 'wp-admin/includes/file.php';
		WP_Filesystem();
		$GLOBALS['wp_filesystem']->delete( wp_upload_dir()['basedir'] . '/wl', true );
		delete_option( 'wl_instalacja' );
		return array( 'ok' => true, 'bledy' => array(), 'cofniete' => $m, 'kit_jak_w_kopii' => ( get_option( 'wl_kopia' )['kit'] ?? null ) === wl_kit_ustawienia() );
	}

	add_action( 'admin_post_wl_wlacznik', function () {
		if ( ! current_user_can( 'manage_options' ) ) {
			wp_die( 'Brak uprawnień.' );
		}
		check_admin_referer( 'wl_wlacznik' );
		set_time_limit( 300 );
		$co = sanitize_key( wp_unslash( $_POST['co'] ?? '' ) );
		$r  = 'cofnij' === $co ? wl_cofnij() : ( 'instaluj' === $co ? wl_instaluj() : array( 'ok' => false, 'bledy' => array( 'Nieznane polecenie.' ) ) );
		update_option( 'wl_raport', wp_json_encode( $r + array( 'czas' => current_time( 'mysql' ) ), JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES ), false );
		wp_safe_redirect( admin_url( 'index.php' ) );
		exit;
	} );

	add_action( 'admin_notices', function () {
		$s = get_current_screen();
		if ( ! $s || 'dashboard' !== $s->id || ! current_user_can( 'manage_options' ) ) {
			return;
		}
		$jest = (bool) get_option( 'wl_instalacja' );
		$rap  = json_decode( (string) get_option( 'wl_raport', '' ), true );
		echo '<div class="notice notice-' . ( $rap && ! $rap['ok'] ? 'error' : 'info' ) . '"><p><strong>Strona „Włącznik”</strong>: ' . ( $jest ? 'zainstalowana jako szkic.' : 'niezainstalowana.' ) . '</p>';
		foreach ( $rap['bledy'] ?? array() as $b ) {
			echo '<p>' . esc_html( $b ) . '</p>';
		}
		if ( $jest && ! empty( $rap['podglad'] ) ) {
			echo '<p><a href="' . esc_url( $rap['podglad'] ) . '">Podgląd</a> | <a href="' . esc_url( $rap['edycja'] ) . '">Edytuj w Elementorze</a></p>';
		}
		echo '<form method="post" action="' . esc_url( admin_url( 'admin-post.php' ) ) . '"><p><input type="hidden" name="action" value="wl_wlacznik"><input type="hidden" name="co" value="' . ( $jest ? 'cofnij' : 'instaluj' ) . '">';
		wp_nonce_field( 'wl_wlacznik' );
		echo '<button class="button ' . ( $jest ? '' : 'button-primary' ) . '">' . ( $jest ? 'Cofnij i usuń nową stronę' : 'Zainstaluj szkic strony' ) . '</button></p></form></div>';
	} );
}
