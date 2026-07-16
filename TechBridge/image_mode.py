"""
Image Mode
==========
Static image / file upload gesture recognition for TechBridge.
Supports: file picker dialog, drag-and-drop path, or directory browse.
"""

import cv2
import numpy as np
import mediapipe as mp
import os
import tkinter as tk
from tkinter import filedialog
from config import (FRAME_WIDTH, FRAME_HEIGHT, SIDEBAR_W, HEADER_H,
                    MIN_DETECTION_CONF, CLR_BG, CLR_PANEL, CLR_ACCENT,
                    CLR_WHITE, CLR_GRAY, CLR_SUCCESS, CLR_ERROR)
from gesture_classifier import GestureClassifier
from sentence_builder import SentenceBuilder
from session_logger import SessionLogger
from tts_engine import TTSEngine
from ui_overlay import (draw_header, draw_sidebar, draw_footer,
                        draw_landmark_skeleton, draw_mode_banner,
                        draw_text_center, put_text, draw_rounded_rect,
                        draw_gradient_rect)


def open_file_dialog():
    """Open a Windows file dialog and return selected image path."""
    root = tk.Tk()
    root.withdraw()
    root.attributes('-topmost', True)
    path = filedialog.askopenfilename(
        title="Select a gesture image",
        filetypes=[
            ("Image files", "*.jpg *.jpeg *.png *.bmp *.webp *.tiff"),
            ("All files", "*.*")
        ]
    )
    root.destroy()
    return path


def process_image(image_path: str, classifier: GestureClassifier):
    """
    Run MediaPipe on a static image and return detection results.
    Returns: (annotated_img, label, confidence, source, hand_found)
    """
    mp_hands = mp.solutions.hands
    img = cv2.imread(image_path)
    if img is None:
        return None, "Load Error", 0.0, "file", False

    # Resize if too large
    h, w = img.shape[:2]
    max_dim = 900
    if max(h, w) > max_dim:
        scale = max_dim / max(h, w)
        img = cv2.resize(img, (int(w*scale), int(h*scale)))

    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    with mp_hands.Hands(
        static_image_mode=True,
        max_num_hands=1,
        min_detection_confidence=MIN_DETECTION_CONF - 0.1  # more lenient for static
    ) as hands:
        results = hands.process(rgb)

    if not results.multi_hand_landmarks:
        return img, "No Hand Found", 0.0, "file", False

    hand_lms = results.multi_hand_landmarks[0]
    h2, w2 = img.shape[:2]
    draw_landmark_skeleton(img, hand_lms, h2, w2)

    label, conf, source = classifier.predict(hand_lms.landmark)
    return img, label, conf, source, True


def run_image_mode(tts: TTSEngine, logger: SessionLogger,
                   initial_path: str = None) -> str:
    """
    Image upload / static image mode.
    Returns next mode string.
    """
    classifier = GestureClassifier()
    sentence   = SentenceBuilder()

    result_img    = None
    current_label = "--"
    current_conf  = 0.0
    current_src   = "--"
    hand_found    = False
    status_msg    = "Press O to open an image file"
    loaded_path   = ""
    flash_val     = 0.0

    controls = [
        ("O", "Open Image"), ("S", "Toggle Voice"),
        ("SPACE", "Add Word"), ("ENTER", "Speak Sentence"),
        ("BKSP", "Undo"), ("C", "Clear"), ("M", "Menu"),
    ]

    # Auto-load if path provided
    if initial_path and os.path.isfile(initial_path):
        result_img, current_label, current_conf, current_src, hand_found = \
            process_image(initial_path, classifier)
        loaded_path = initial_path
        status_msg  = f"Loaded: {os.path.basename(initial_path)}"
        if hand_found:
            logger.log(current_label, source="image", confidence=current_conf)
            tts.speak(current_label, prefix="Gesture detected: ")
            flash_val = 0.35

    while True:
        # ── Build canvas ──────────────────────────────────────────────────
        canvas = np.full((FRAME_HEIGHT, FRAME_WIDTH, 3), CLR_BG, dtype=np.uint8)
        main_w = FRAME_WIDTH - SIDEBAR_W

        if result_img is not None:
            # Fit image into main area
            rh, rw = result_img.shape[:2]
            avail_h = FRAME_HEIGHT - HEADER_H - FOOTER_H - 20
            avail_w = main_w - 20
            scale = min(avail_w / rw, avail_h / rh)
            new_w, new_h = int(rw * scale), int(rh * scale)
            resized = cv2.resize(result_img, (new_w, new_h))
            ox = (main_w - new_w) // 2
            oy = HEADER_H + 10
            canvas[oy:oy+new_h, ox:ox+new_w] = resized

            # Border around image
            cv2.rectangle(canvas, (ox-2, oy-2), (ox+new_w+2, oy+new_h+2),
                          CLR_ACCENT, 2)
        else:
            # Empty state prompt
            draw_text_center(canvas, "No image loaded", main_w//2,
                             FRAME_HEIGHT//2 - 30, font_scale=0.9, color=CLR_GRAY)
            draw_text_center(canvas, "Press  O  to open an image file",
                             main_w//2, FRAME_HEIGHT//2 + 10,
                             font_scale=0.6, color=CLR_ACCENT)

        draw_mode_banner(canvas, "IMAGE UPLOAD")

        draw_header(canvas, "Image", tts.enabled, 0)
        draw_sidebar(canvas, current_label, current_conf, current_src,
                     sentence.get_display(), sentence.word_count(),
                     logger.get_recent(8), flash=flash_val)
        draw_footer(canvas, controls)

        # Status bar
        put_text(canvas, status_msg, 15, FRAME_HEIGHT - FOOTER_H - 8,
                 scale=0.45, color=CLR_GRAY)

        flash_val = max(0.0, flash_val - 0.05)

        cv2.imshow("TechBridge", canvas)
        key = cv2.waitKey(30) & 0xFF

        if key == ord('q') or key == 27:
            return "quit"

        elif key == ord('m'):
            return "menu"

        elif key == ord('o'):
            path = open_file_dialog()
            if path:
                result_img, current_label, current_conf, current_src, hand_found = \
                    process_image(path, classifier)
                loaded_path = path
                status_msg  = f"Loaded: {os.path.basename(path)}"
                if hand_found:
                    logger.log(current_label, source="image",
                               confidence=current_conf)
                    tts.speak(current_label, prefix="Gesture detected: ")
                    flash_val = 0.35
                else:
                    status_msg = "No hand detected in image. Try another."
                    tts.speak_now("No hand detected")

        elif key == ord('s'):
            on = tts.toggle()
            tts.speak_now("Voice " + ("on" if on else "off"))

        elif key == ord(' '):
            if current_label not in ("—", "No Hand Found", "Load Error",
                                     "No Hand", "Unknown"):
                if sentence.add_word(current_label, force=True):
                    tts.speak_now(f"Added: {current_label}")

        elif key == 13:  # ENTER
            sent = sentence.get_sentence()
            if sent:
                logger.log_sentence(sent, source="sentence")
                tts.speak_sentence(sent)

        elif key == 8:  # BACKSPACE
            removed = sentence.undo()
            if removed:
                tts.speak_now(f"Removed {removed}")

        elif key == ord('c'):
            sentence.clear()
