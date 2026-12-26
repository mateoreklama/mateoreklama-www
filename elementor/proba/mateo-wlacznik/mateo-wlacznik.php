<?php
/* Plugin Name: MATEO Włącznik (test) */
add_action('wp_enqueue_scripts',function(){wp_enqueue_style('wl',plugins_url('wl.css',__FILE__),[], '1');},99);
add_filter('body_class',function($c){$c[]='wl';return $c;});
