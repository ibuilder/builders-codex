<?php
/**
 * Plugin Name: Codex RFI Log
 * Description: A simple RFI log for one construction project.
 * Version:     1.0.0
 * License:     GPL-2.0-or-later
 */

defined( 'ABSPATH' ) || exit; // Nobody opens this file directly.

// 1. Tell WordPress that RFIs exist.
add_action( 'init', function () {
	register_post_type( 'codex_rfi', array(
		'labels'          => array(
			'name'          => 'RFIs',
			'singular_name' => 'RFI',
			'add_new_item'  => 'Add RFI',
			'edit_item'     => 'Edit RFI',
		),
		'public'          => false,
		'show_ui'         => true,
		'menu_icon'       => 'dashicons-clipboard',
		'supports'        => array( 'title', 'editor' ),
	) );
} );

// 2. The extra blanks on the form.
function codex_rfi_fields() {
	return array(
		'court'  => array( 'Ball in court', 'text' ),
		'due'    => array( 'Answer due', 'date' ),
		'answer' => array( 'Answer', 'text' ),
	);
}

add_action( 'add_meta_boxes', function () {
	add_meta_box( 'codex_rfi', 'RFI details', 'codex_rfi_form', 'codex_rfi' );
} );

function codex_rfi_form( $post ) {
	wp_nonce_field( 'codex_rfi_save', 'codex_rfi_nonce' );
	foreach ( codex_rfi_fields() as $key => $field ) {
		printf(
			'<p><label>%1$s<br><input type="%2$s" name="codex_%3$s" value="%4$s" class="widefat"></label></p>',
			esc_html( $field[0] ),
			esc_attr( $field[1] ),
			esc_attr( $key ),
			esc_attr( get_post_meta( $post->ID, "codex_$key", true ) )
		);
	}
}

// 3. Save the blanks, but only after checking who is asking.
add_action( 'save_post_codex_rfi', function ( $post_id ) {
	$nonce = isset( $_POST['codex_rfi_nonce'] ) ? sanitize_key( $_POST['codex_rfi_nonce'] ) : '';
	if ( ! wp_verify_nonce( $nonce, 'codex_rfi_save' ) || ! current_user_can( 'edit_post', $post_id ) ) {
		return;
	}
	foreach ( array_keys( codex_rfi_fields() ) as $key ) {
		if ( isset( $_POST[ "codex_$key" ] ) ) {
			update_post_meta( $post_id, "codex_$key", sanitize_text_field( wp_unslash( $_POST[ "codex_$key" ] ) ) );
		}
	}
} );

// 4. Show the log on any page with [rfi_log].
add_shortcode( 'rfi_log', function () {
	if ( ! current_user_can( 'edit_posts' ) ) {
		return '<p>Please sign in to see the RFI log.</p>';
	}
	$rfis = get_posts( array(
		'post_type'   => 'codex_rfi',
		'numberposts' => 200,
		'order'       => 'ASC',
	) );
	$html = '<table><thead><tr><th>RFI</th><th>Ball in court</th><th>Due</th><th>Status</th></tr></thead><tbody>';
	foreach ( $rfis as $rfi ) {
		$due    = get_post_meta( $rfi->ID, 'codex_due', true );
		$answer = get_post_meta( $rfi->ID, 'codex_answer', true );
		$status = 'Open';
		if ( $answer ) {
			$status = 'Answered';
		} elseif ( $due && $due < wp_date( 'Y-m-d' ) ) {
			$status = 'OVERDUE';
		}
		$html .= sprintf(
			'<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>',
			esc_html( $rfi->post_title ),
			esc_html( get_post_meta( $rfi->ID, 'codex_court', true ) ),
			esc_html( $due ),
			esc_html( $status )
		);
	}
	return $html . '</tbody></table>';
} );
