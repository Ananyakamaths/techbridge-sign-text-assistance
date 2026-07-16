"""
Test Samples Mode
=================
Browse pre-loaded ISL sample images with arrow key navigation.
Auto-detects gesture and speaks it.
"""

import cv2
import os
import numpy as np
from config import (TEST_SAMPLES_DIR, FRAME_WIDTH, FRAME_HEIGHT,
                    SIDEBAR_W, HEADER_H, FOOTER_H, CLR_BG, CLR_ACCENT,
                    CLR_WHITE, CLR_GRAY, CLR_GOLD, CLR_PANEL)
from gesture_classifier import GestureClassifier
from session_logger import SessionLogger
from tts_engine import TTSEngine
from sentence_builder import SentenceBuilder
from ui_overlay import (draw_header, draw_sidebar, draw_footer,
                        draw_landmark_skeleton, draw_mode_banner,
                        draw_text_center, put_text, draw_rounded_rect)
from image_mode import process_image


SUPPORTED_EXTS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}


def get_sample_images():
    """Return sorted list of image paths in test_samples/."""
    images = []
    if not os.path.isdir(TEST_SAMPLES_DIR):
        return images
    for f in sorted(os.listdir(TEST_SAMPLES_DIR)):
        if os.path.splitext(f)[1].lower() in SUPPORTED_EXTS:
            images.append(os.path.join(TEST_SAMPLES_DIR, f))
    return images


def run_test_mode(tts: TTSEngine, logger: SessionLogger) -> str:
    """Browse and test pre-loaded ISL sample images."""
    classifier = GestureClassifier()
    sentence   = SentenceBuilder()
    samples    = get_sample_images()

    current_idx   = 0
    result_img    = None
    current_label = "--"
    current_conf  = 0.0
    current_src   = "--"
    flash_val     = 0.0

    controls = [
        ("A", "Prev"), ("D", "Next"),
        ("S", "Toggle Voice"), ("SPACE", "Add Word"),
        ("ENTER", "Speak"), ("BKSP", "Undo"),
        ("C", "Clear"), ("M", "Menu"),
    ]

    def load_sample(idx):
        if not samples:
            return None, "No Samples", 0.0, "--", False
        path = samples[idx % len(samples)]
        return process_image(path, classifier)

    if samples:
        result_img, current_label, current_conf, current_src, hf = load_sample(0)
        if hf:
            tts.speak(current_label, prefix="Sample: ")
            logger.log(current_label, source="test_sample", confidence=current_conf)
            flash_val = 0.35

    while True:
        # ── Canvas ────────────────────────────────────────────────────────
        canvas = np.full((FRAME_HEIGHT, FRAME_WIDTH, 3), CLR_BG, dtype=np.uint8)
        main_w = FRAME_WIDTH - SIDEBAR_W

        if not samples:
            draw_text_center(canvas, "No test samples found!", main_w//2,
                             FRAME_HEIGHT//2 - 20, font_scale=0.9, color=CLR_GOLD)
            draw_text_center(canvas,
                             f"Place images in: {TEST_SAMPLES_DIR}",
                             main_w//2, FRAME_HEIGHT//2 + 20,
                             font_scale=0.5, color=CLR_GRAY)
        else:
            # Show image
            if result_img is not None:
                rh, rw = result_img.shape[:2]
                avail_h = FRAME_HEIGHT - HEADER_H - FOOTER_H - 60
                avail_w = main_w - 20
                scale = min(avail_w / rw, avail_h / rh)
                new_w, new_h = int(rw * scale), int(rh * scale)
                resized = cv2.resize(result_img, (new_w, new_h))
                ox = (main_w - new_w) // 2
                oy = HEADER_H + 30
                canvas[oy:oy+new_h, ox:ox+new_w] = resized
                cv2.rectangle(canvas, (ox-2, oy-2), (ox+new_w+2, oy+new_h+2),
                              CLR_ACCENT, 2)

            # Image counter + filename
            fname = os.path.basename(samples[current_idx % len(samples)])
            put_text(canvas, f"[{current_idx+1}/{len(samples)}] {fname}",
                     15, HEADER_H + 20, scale=0.55, color=CLR_GOLD)

            # Nav arrows hint
            put_text(canvas, "A: PREV", 15, FRAME_HEIGHT - FOOTER_H - 15,
                     scale=0.5, color=CLR_GRAY)
            put_text(canvas, "D: NEXT", main_w - 90, FRAME_HEIGHT - FOOTER_H - 15,
                     scale=0.5, color=CLR_GRAY)

        draw_mode_banner(canvas, "TEST SAMPLES")
        draw_header(canvas, "Test", tts.enabled, 0)
        draw_sidebar(canvas, current_label, current_conf, current_src,
                     sentence.get_display(), sentence.word_count(),
                     logger.get_recent(8), flash=flash_val)
        draw_footer(canvas, controls)

        flash_val = max(0.0, flash_val - 0.06)
        cv2.imshow("TechBridge", canvas)

        key = cv2.waitKey(40) & 0xFF

        if key == ord('q') or key == 27:
            return "quit"
        elif key == ord('m'):
            return "menu"

        elif key == 83 or key == ord('d'):  # → Right arrow
            current_idx += 1
            result_img, current_label, current_conf, current_src, hf = \
                load_sample(current_idx)
            if hf:
                tts.speak(current_label, prefix="Sample: ")
                logger.log(current_label, source="test_sample",
                           confidence=current_conf)
                flash_val = 0.35

        elif key == 81 or key == ord('a'):  # ← Left arrow
            current_idx -= 1
            if current_idx < 0:
                current_idx = max(0, len(samples) - 1)
            result_img, current_label, current_conf, current_src, hf = \
                load_sample(current_idx)
            if hf:
                tts.speak(current_label, prefix="Sample: ")
                logger.log(current_label, source="test_sample",
                           confidence=current_conf)
                flash_val = 0.35

        elif key == ord('s'):
            on = tts.toggle()
            tts.speak_now("Voice " + ("on" if on else "off"))

        elif key == ord(' '):
            if current_label not in ("—", "No Hand Found", "No Samples", "Unknown"):
                if sentence.add_word(current_label, force=True):
                    tts.speak_now(f"Added: {current_label}")

        elif key == 13:
            sent = sentence.get_sentence()
            if sent:
                logger.log_sentence(sent)
                tts.speak_sentence(sent)

        elif key == 8:
            removed = sentence.undo()
            if removed:
                tts.speak_now(f"Removed {removed}")

        elif key == ord('c'):
            sentence.clear()
