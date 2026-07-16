"""
Camera Mode
===========
Live webcam gesture recognition loop with full TechBridge UI.
"""

import cv2
import time
import mediapipe as mp
from config import (CAMERA_INDEX, FRAME_WIDTH, FRAME_HEIGHT,
                    GESTURE_CONFIRM_FRAMES, MIN_DETECTION_CONF,
                    MIN_TRACKING_CONF, MAX_HANDS, SIDEBAR_W, HEADER_H, FOOTER_H)
from gesture_classifier import GestureClassifier
from tts_engine import TTSEngine
from sentence_builder import SentenceBuilder
from session_logger import SessionLogger
from ui_overlay import (draw_header, draw_sidebar, draw_footer,
                        draw_no_hand_status, draw_mode_banner,
                        draw_landmark_skeleton)


def run_camera_mode(tts: TTSEngine, logger: SessionLogger) -> str:
    """
    Run the live camera recognition loop.
    Returns the next mode to switch to.
    """
    mp_hands   = mp.solutions.hands
    classifier = GestureClassifier()
    sentence   = SentenceBuilder()

    cap = cv2.VideoCapture(CAMERA_INDEX)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH,  FRAME_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)
    cap.set(cv2.CAP_PROP_FPS, 30)

    if not cap.isOpened():
        return "menu"

    hands = mp_hands.Hands(
        static_image_mode=False,
        max_num_hands=MAX_HANDS,
        min_detection_confidence=MIN_DETECTION_CONF,
        min_tracking_confidence=MIN_TRACKING_CONF
    )

    # State
    current_label  = "--"
    current_conf   = 0.0
    current_source = "--"
    confirm_buf    = []         # rolling window of predictions for smoothing
    flash_val      = 0.0
    prev_confirmed = None
    fps_t          = time.time()
    fps            = 0.0
    frame_count    = 0

    controls = [
        ("S", "Toggle Voice"), ("SPACE", "Add Word"),
        ("ENTER", "Speak Sentence"), ("BKSP", "Undo"),
        ("C", "Clear Sentence"), ("M", "Menu"), ("Q", "Quit"),
    ]

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        H, W  = frame.shape[:2]
        frame_count += 1

        # FPS
        if frame_count % 15 == 0:
            fps = 15 / (time.time() - fps_t + 1e-9)
            fps_t = time.time()

        # ── MediaPipe ──────────────────────────────────────────────────────
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        rgb.flags.writeable = False
        results = hands.process(rgb)
        rgb.flags.writeable = True

        hand_detected = False
        if results.multi_hand_landmarks:
            for hand_lms in results.multi_hand_landmarks:
                hand_detected = True
                # Draw skeleton
                draw_landmark_skeleton(frame, hand_lms, H, W)
                # Classify
                label, conf, source = classifier.predict(hand_lms.landmark)

                # Smoothing buffer
                confirm_buf.append(label)
                if len(confirm_buf) > GESTURE_CONFIRM_FRAMES:
                    confirm_buf.pop(0)

                # Majority vote
                from collections import Counter
                vote = Counter(confirm_buf).most_common(1)[0]
                confirmed_label = vote[0]
                confirmed_count = vote[1]

                if confirmed_count >= GESTURE_CONFIRM_FRAMES * 0.65:
                    current_label  = confirmed_label
                    current_conf   = conf
                    current_source = source

                    if confirmed_label != prev_confirmed:
                        prev_confirmed = confirmed_label
                        flash_val = 0.35
                        logger.log(confirmed_label, source="camera",
                                   confidence=conf)
                        tts.speak(confirmed_label,
                                  prefix="Gesture detected: ")
                break  # process first hand

        else:
            confirm_buf.clear()
            current_label  = "No Hand"
            current_conf   = 0.0
            current_source = "—"
            prev_confirmed = None

        # ── Build UI canvas ────────────────────────────────────────────────
        # Crop frame to main area (left portion)
        main_w = W - SIDEBAR_W
        display = frame[:, :main_w].copy()

        # Pad to full height
        canvas = display

        if not hand_detected:
            draw_no_hand_status(canvas)

        draw_mode_banner(canvas, "LIVE CAMERA")

        # Composite: put camera feed then add sidebar on a wider canvas
        full = cv2.copyMakeBorder(canvas, 0, 0, 0, SIDEBAR_W,
                                  cv2.BORDER_CONSTANT, value=(28, 28, 40))

        draw_header(full, "Camera", tts.enabled, fps)
        draw_sidebar(full, current_label, current_conf, current_source,
                     sentence.get_display(), sentence.word_count(),
                     logger.get_recent(8), flash=flash_val)
        draw_footer(full, controls)

        flash_val = max(0.0, flash_val - 0.04)

        cv2.imshow("TechBridge", full)

        # ── Key handling ───────────────────────────────────────────────────
        key = cv2.waitKey(1) & 0xFF

        if key == ord('q') or key == 27:
            cap.release(); hands.close()
            return "quit"

        elif key == ord('m'):
            cap.release(); hands.close()
            return "menu"

        elif key == ord('s'):
            on = tts.toggle()
            tts.speak_now("Voice " + ("on" if on else "off"))

        elif key == ord(' '):  # SPACE — add word
            if current_label not in ("No Hand", "—", "Unknown"):
                if sentence.add_word(current_label, force=True):
                    tts.speak_now(f"Added: {current_label}")

        elif key == 13:  # ENTER — speak sentence
            sent = sentence.get_sentence()
            if sent:
                logger.log_sentence(sent, source="sentence")
                tts.speak_sentence(sent)

        elif key == 8:  # BACKSPACE — undo
            removed = sentence.undo()
            if removed:
                tts.speak_now(f"Removed {removed}")

        elif key == ord('c'):
            sentence.clear()

        elif key == ord('r'):
            cap.release(); hands.close()
            return "train"

    cap.release()
    hands.close()
    return "menu"
