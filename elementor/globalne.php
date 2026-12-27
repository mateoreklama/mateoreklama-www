<?php
/**
 * Dopisuje kolory i typografię „WŁ …” do Ustawień witryny Elementora.
 * Wklej do WPCode jako PHP Snippet, uruchom raz. Istniejących kolorów i fontów nie zmienia, drugie uruchomienie nic nie dodaje.
 * Stałe _id są potrzebne, bo szablony JSON odwołują się do nich przez __globals__.
 */
add_action( 'admin_init', function () {
	if ( get_option( 'wl_globalne_v1' ) || ! current_user_can( 'manage_options' ) || ! did_action( 'elementor/loaded' ) ) {
		return;
	}
	$kit = \Elementor\Plugin::$instance->kits_manager->get_active_kit();
	if ( ! $kit || ! $kit->get_id() ) {
		return;
	}
	update_option( 'wl_globalne_kopia', get_post_meta( $kit->get_id(), '_elementor_page_settings', true ), false );

	$kolory = array(
		'wlzolty'   => array( 'WŁ Żółty (akcent)', '#FFC937' ),
		'wlnoc'     => array( 'WŁ Noc (tło ciemne)', '#0D0F13' ),
		'wlsciana'  => array( 'WŁ Ściana (tło ciemne 2)', '#171A20' ),
		'wlpanel'   => array( 'WŁ Panel (karta ciemna)', '#20242B' ),
		'wlbialy'   => array( 'WŁ Tekst na ciemnym', '#F4F2EB' ),
		'wlcichyc'  => array( 'WŁ Opis na ciemnym', '#D8D6CE' ),
		'wlliniac'  => array( 'WŁ Linia na ciemnym', '#424853' ),
		'wljasny'   => array( 'WŁ Papier (tło jasne)', '#F7F6F0' ),
		'wljasny2'  => array( 'WŁ Papier 2 (karta jasna)', '#ECEAE1' ),
		'wlpanelj'  => array( 'WŁ Panel jasny', '#FDFCF9' ),
		'wltusz'    => array( 'WŁ Tekst na jasnym', '#181B20' ),
		'wlcichyj'  => array( 'WŁ Opis na jasnym', '#434852' ),
		'wlliniaj'  => array( 'WŁ Linia na jasnym', '#CAC7BD' ),
		'wlczarny'  => array( 'WŁ Czarny (na żółtym)', '#101214' ),
		'wlzgasz'   => array( 'WŁ Zgaszony', '#727882' ),
	);
	// nazwa, krój, grubość, rozmiar (px, rem albo clamp), interlinia w em, światło w em
	$typo = array(
		'wlh1'     => array( 'WŁ H1', 'WL Archivo Expanded', '800', 'clamp(2.7rem,5.2vw,6rem)', 1, -0.035 ),
		'wlh2'     => array( 'WŁ H2', 'WL Archivo Expanded', '800', 'clamp(2.1rem,4.4vw,4.6rem)', 1.05, -0.035 ),
		'wlh2s'    => array( 'WŁ H2 średni', 'WL Archivo Expanded', '800', 'clamp(2rem,3.7vw,3.8rem)', 1.05, -0.035 ),
		'wlh3'     => array( 'WŁ H3', 'WL Archivo Expanded', '800', '1.375rem', 1.2, -0.01 ),
		'wlusluga' => array( 'WŁ Nazwa usługi', 'WL Archivo Expanded', '800', 'clamp(2rem,min(5.4vw,8.6svh),6rem)', 1.1, -0.045 ),
		'wltekst'  => array( 'WŁ Tekst', 'WL Familjen', '400', '1.0625rem', 1.6, 0 ),
		'wllead'   => array( 'WŁ Lead', 'WL Familjen', '400', '1.2rem', 1.6, 0 ),
		'wlprzyc'  => array( 'WŁ Przycisk i link', 'WL Familjen', '700', '1.0625rem', 1.6, 0 ),
		'wlmaly'   => array( 'WŁ Mały', 'WL Familjen', '500', '.9375rem', 1.6, 0 ),
	);

	$jest = function ( $klucz ) use ( $kit ) {
		return wp_list_pluck( (array) $kit->get_settings( $klucz ), '_id' );
	};
	$mam = $jest( 'custom_colors' );
	foreach ( $kolory as $id => $k ) {
		if ( ! in_array( $id, $mam, true ) ) {
			$kit->add_repeater_row( 'custom_colors', array( '_id' => $id, 'title' => $k[0], 'color' => $k[1] ) );
		}
	}
	$mam = $jest( 'custom_typography' );
	foreach ( $typo as $id => $t ) {
		if ( ! in_array( $id, $mam, true ) ) {
			$kit->add_repeater_row( 'custom_typography', array(
				'_id'                       => $id,
				'title'                     => $t[0],
				'typography_typography'     => 'custom',
				'typography_font_family'    => $t[1],
				'typography_font_weight'    => $t[2],
				'typography_font_size'      => array( 'unit' => 'custom', 'size' => $t[3] ),
				'typography_line_height'    => array( 'unit' => 'em', 'size' => $t[4] ),
				'typography_letter_spacing' => array( 'unit' => 'em', 'size' => $t[5] ),
			) );
		}
	}
	\Elementor\Plugin::$instance->files_manager->clear_cache();
	update_option( 'wl_globalne_v1', 1, false );
} );
