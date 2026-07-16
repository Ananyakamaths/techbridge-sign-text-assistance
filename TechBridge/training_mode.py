"""
Training Mode
=============
Interactive mode to record ISL landmark samples and retrain the model.
Supports any ISL sign — type label name, then capture 60 samples.
"""

import cv2
import numpy as np
import time
import mediapipe as mp
from config import (CAMERA_INDEX, FRAME_WIDTH, FRAME_HEIGHT, SIDEBAR_W,
                    HEADER_H, FOOTER_H, TRAINING_SAMPLES,
                    MIN_DETECTION_CONF, MIN_TRACKING_CONF,
                    CLR_BG, CLR_PANEL, CLR_ACCENT, CLR_ACCENT2,
                    CLR_WHITE, CLR_GRAY, CLR_WARN, CLR_SUCCESS, CLR_ERROR,
                    CLR_GOLD, CLR_YELLOW)
from gesture_classifier import normalize_landmarks
from model_trainer import (save_sample, train_model, get_class_counts,
                           normalize_landmarks_from_list)
from isl_dictionary import get_all_labels, get_info
from ui_overlay import (draw_header, draw_footer, draw_landmark_skeleton,
                        draw_text_center, put_text, draw_rounded_rect,
                        draw_gradient_rect)
from tts_engine import TTSEngine


STATE_ENTER_LABEL   = "enter_label"
STATE_PREVIEW       = "preview"
STATE_COLLECTING    = "collecting"
STATE_DONE          = "done"
STATE_TRAINING      = "training"


def run_training_mode(tts: TTSEngine) -> str:
    """Interactive training mode. Returns next mode."""
    mp_hands = mp.solutions.hands

    cap = cv2.VideoCapture(CAMERA_INDEX)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH,  FRAME_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)

    hands = mp_hands.Hands(
        static_image_mode=False, max_num_hands=1,
        min_detection_confidence=MIN_DETECTION_CONF,
        min_tracking_confidence=MIN_TRACKING_CONF
    )

    state        = STATE_ENTER_LABEL
    label_input  = ""
    collected    = 0
    train_result = None
    class_counts = get_class_counts()
    all_isl      = get_all_labels()
    suggestions  = []
    error_msg    = ""
    countdown    = 3
    countdown_t  = 0.0

    controls_label   = [("ENTER", "Confirm Label"), ("ESC", "Back to Menu"),
                        ("BKSP", "Delete Char")]
    controls_preview = [("SPACE", "Start Recording"), ("ESC", "Cancel")]
    controls_collect = [("P", "Pause"), ("ESC", "Cancel")]
    controls_done    = [("T", "Train Now"), ("N", "New Sign"),
                        ("M", "Menu"), ("Q", "Quit")]

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        frame = cv2.flip(frame, 1)
        H, W  = frame.shape[:2]

        # MediaPipe
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        rgb.flags.writeable = False
        results = hands.process(rgb)
        rgb.flags.writeable = True

        hand_lms    = None
        hand_found  = False
        if results.multi_hand_landmarks:
            hand_lms   = results.multi_hand_landmarks[0]
            hand_found = True
            draw_landmark_skeleton(frame, hand_lms, H, W)

        # ── Build full canvas ──────────────────────────────────────────────
        main_w  = W - SIDEBAR_W
        main_frame = frame[:, :main_w].copy()
        canvas  = cv2.copyMakeBorder(main_frame, 0, 0, 0, SIDEBAR_W,
                                     cv2.BORDER_CONSTANT, value=CLR_PANEL)

        draw_gradient_rect(canvas, W-SIDEBAR_W, 0, W, H, (28, 28, 40), (20, 30, 50))

        # ── STATE: Enter Label ─────────────────────────────────────────────
        if state == STATE_ENTER_LABEL:
            # Dark overlay on camera
            overlay = canvas.copy()
            cv2.rectangle(overlay, (0, HEADER_H), (main_w, H-FOOTER_H),
                          (0, 0, 0), -1)
            cv2.addWeighted(overlay, 0.55, canvas, 0.45, 0, canvas)

            draw_text_center(canvas, "TRAIN A NEW ISL SIGN",
                             main_w//2, HEADER_H + 60,
                             font_scale=1.0, color=CLR_ACCENT, thickness=2)

            # Input box
            bx, by = main_w//2 - 220, HEADER_H + 100
            draw_rounded_rect(canvas, bx, by, bx+440, by+60, CLR_PANEL, 10)
            cv2.rectangle(canvas, (bx, by), (bx+440, by+60), CLR_ACCENT, 2)
            cursor = "|" if int(time.time() * 2) % 2 == 0 else ""
            put_text(canvas, label_input + cursor, bx+16, by+38,
                     scale=0.9, color=CLR_WHITE, thickness=1)
            put_text(canvas, "Type gesture label (e.g. Hello, A, Water, Thank You):",
                     bx, by-22, scale=0.48, color=CLR_GRAY)

            # Suggestions from ISL dict
            if label_input:
                suggestions = [l for l in all_isl
                               if label_input.lower() in l.lower()][:6]
                if suggestions:
                    put_text(canvas, "ISL Dictionary suggestions:", bx, by+80,
                             scale=0.45, color=CLR_GRAY)
                    for si, sug in enumerate(suggestions):
                        sx = bx + si * 140
                        draw_rounded_rect(canvas, sx, by+90, sx+130, by+118,
                                          CLR_ACCENT2, 6)
                        put_text(canvas, sug, sx+6, by+110, scale=0.5,
                                 color=CLR_WHITE)

            # Class counts
            put_text(canvas, "Trained classes:", main_w//2 - 180,
                     H - FOOTER_H - 80, scale=0.5, color=CLR_GRAY)
            cc_str = "  ".join(f"{k}({v})" for k, v in
                                list(class_counts.items())[:8])
            put_text(canvas, cc_str or "None yet",
                     main_w//2 - 180, H - FOOTER_H - 58,
                     scale=0.43, color=CLR_ACCENT)
            if error_msg:
                draw_text_center(canvas, error_msg, main_w//2,
                                 H - FOOTER_H - 30, font_scale=0.55,
                                 color=CLR_ERROR)

        # ── STATE: Preview ─────────────────────────────────────────────────
        elif state == STATE_PREVIEW:
            put_text(canvas, f"Gesture: {label_input}", 20, HEADER_H + 40,
                     scale=0.9, color=CLR_GOLD, thickness=2)
            info = get_info(label_input)
            put_text(canvas, info.get("description", ""),
                     20, HEADER_H + 70, scale=0.5, color=CLR_GRAY)

            existing = class_counts.get(label_input, 0)
            put_text(canvas, f"Existing samples: {existing}",
                     20, HEADER_H + 100, scale=0.55, color=CLR_ACCENT)
            put_text(canvas, f"Will collect: {TRAINING_SAMPLES} more samples",
                     20, HEADER_H + 125, scale=0.5, color=CLR_GRAY)

            if hand_found:
                draw_text_center(canvas, "Hand detected [OK]",
                                 main_w//2, H//2,
                                 font_scale=0.8, color=CLR_SUCCESS)
                draw_text_center(canvas, "Press SPACE to start recording",
                                 main_w//2, H//2 + 40,
                                 font_scale=0.6, color=CLR_ACCENT)
            else:
                draw_text_center(canvas, "Show your hand to the camera",
                                 main_w//2, H//2,
                                 font_scale=0.7, color=CLR_WARN)

        # ── STATE: Collecting ──────────────────────────────────────────────
        elif state == STATE_COLLECTING:
            # Countdown overlay
            if time.time() - countdown_t < 3 and countdown > 0:
                remaining = 3 - int(time.time() - countdown_t)
                draw_text_center(canvas, str(remaining),
                                 main_w//2, H//2 - 40,
                                 font_scale=4.0, color=CLR_ACCENT, thickness=4)
                draw_text_center(canvas, "Get ready!",
                                 main_w//2, H//2 + 60,
                                 font_scale=0.8, color=CLR_WARN)
            else:
                # Actively collecting
                if hand_found and hand_lms:
                    feat = normalize_landmarks(hand_lms.landmark).tolist()
                    save_sample(label_input, feat)
                    collected += 1
                    class_counts = get_class_counts()

                # Progress bar
                prog = collected / TRAINING_SAMPLES
                bx, by = 40, H//2
                bw, bh = main_w - 80, 30
                cv2.rectangle(canvas, (bx, by), (bx+bw, by+bh), (50,50,50), -1)
                filled = int(bw * min(prog, 1.0))
                if filled > 0:
                    cv2.rectangle(canvas, (bx, by), (bx+filled, by+bh),
                                  CLR_SUCCESS, -1)
                draw_text_center(canvas,
                                 f"Recording: {collected}/{TRAINING_SAMPLES}",
                                 main_w//2, H//2 - 30,
                                 font_scale=0.8, color=CLR_GOLD, thickness=1)

                if not hand_found:
                    draw_text_center(canvas, "Keep hand visible!",
                                     main_w//2, H//2 + 50,
                                     font_scale=0.7, color=CLR_WARN)

                if collected >= TRAINING_SAMPLES:
                    state = STATE_DONE
                    collected = 0

        # ── STATE: Done ────────────────────────────────────────────────────
        elif state == STATE_DONE:
            draw_text_center(canvas, f"Samples collected for: {label_input}",
                             main_w//2, H//2 - 40,
                             font_scale=0.9, color=CLR_SUCCESS, thickness=2)
            class_counts = get_class_counts()
            total = sum(class_counts.values())
            put_text(canvas, f"Total dataset size: {total} samples across "
                     f"{len(class_counts)} classes",
                     30, H//2 + 10, scale=0.55, color=CLR_GRAY)
            put_text(canvas, "Press T to train the model with all collected data",
                     30, H//2 + 40, scale=0.55, color=CLR_ACCENT)
            put_text(canvas, "Press N to collect another gesture",
                     30, H//2 + 65, scale=0.55, color=CLR_ACCENT2)

        # ── STATE: Training ────────────────────────────────────────────────
        elif state == STATE_TRAINING:
            draw_text_center(canvas, "Training model...",
                             main_w//2, H//2 - 20,
                             font_scale=1.0, color=CLR_ACCENT, thickness=2)
            if train_result:
                acc, n_cls, cls_list = train_result
                draw_text_center(canvas,
                                 f"Accuracy: {acc*100:.1f}%  |  "
                                 f"Classes: {n_cls}",
                                 main_w//2, H//2 + 30,
                                 font_scale=0.8, color=CLR_SUCCESS)
                put_text(canvas, "Model saved! Press M for Menu or N for new sign",
                         30, H//2 + 70, scale=0.55, color=CLR_GRAY)

        # ── Sidebar: class info ────────────────────────────────────────────
        sx = W - SIDEBAR_W
        put_text(canvas, "TRAINING PANEL", sx+16, HEADER_H+25,
                 scale=0.6, color=CLR_ACCENT, thickness=1)
        put_text(canvas, f"Label: {label_input or '--'}",
                 sx+16, HEADER_H+55, scale=0.65, color=CLR_GOLD)
        put_text(canvas, f"State: {state.replace('_',' ').title()}",
                 sx+16, HEADER_H+80, scale=0.5, color=CLR_GRAY)

        cy = HEADER_H + 120
        put_text(canvas, "TRAINED SIGNS:", sx+16, cy, scale=0.5, color=CLR_GRAY)
        cy += 25
        for lab, cnt in sorted(class_counts.items())[:15]:
            bar_w = int((SIDEBAR_W - 40) * min(cnt / TRAINING_SAMPLES, 1.0))
            cv2.rectangle(canvas, (sx+16, cy-12), (sx+16+bar_w, cy),
                          CLR_ACCENT2, -1)
            put_text(canvas, f"{lab}: {cnt}", sx+18, cy-1,
                     scale=0.4, color=CLR_WHITE)
            cy += 18
            if cy > H - FOOTER_H - 20:
                break

        # ── Header & Footer ────────────────────────────────────────────────
        draw_header(canvas, "Train", tts.enabled, 0)
        controls = (controls_label if state == STATE_ENTER_LABEL
                    else controls_preview if state == STATE_PREVIEW
                    else controls_collect if state == STATE_COLLECTING
                    else controls_done)
        draw_footer(canvas, controls)

        cv2.imshow("TechBridge", canvas)
        key = cv2.waitKey(1) & 0xFF

        # ── Global keys ────────────────────────────────────────────────────
        if key == ord('q'):
            cap.release(); hands.close()
            return "quit"

        elif key == 27 or key == ord('m'):  # ESC / M
            if state in (STATE_DONE, STATE_TRAINING):
                cap.release(); hands.close()
                return "menu"
            elif state in (STATE_PREVIEW, STATE_COLLECTING):
                state = STATE_ENTER_LABEL
                label_input = ""
                collected   = 0
            else:
                cap.release(); hands.close()
                return "menu"

        # ── State-specific keys ────────────────────────────────────────────
        if state == STATE_ENTER_LABEL:
            if key == 8:   # Backspace
                label_input = label_input[:-1]
                error_msg = ""
            elif key == 13:  # Enter
                label_input = label_input.strip()
                if len(label_input) < 1:
                    error_msg = "Label cannot be empty!"
                else:
                    state = STATE_PREVIEW
                    error_msg = ""
            elif 32 <= key < 127:
                label_input += chr(key)
                error_msg = ""

        elif state == STATE_PREVIEW:
            if key == ord(' '):
                if hand_found:
                    state       = STATE_COLLECTING
                    collected   = 0
                    countdown_t = time.time()

        elif state == STATE_COLLECTING:
            pass  # collection is automatic in loop above

        elif state == STATE_DONE:
            if key == ord('t'):
                state = STATE_TRAINING
                train_result = None
                try:
                    train_result = train_model()
                    tts.speak_now("Model trained successfully")
                except Exception as e:
                    tts.speak_now("Training failed")
                    print(f"[Training] Error: {e}")

            elif key == ord('n'):
                state       = STATE_ENTER_LABEL
                label_input = ""
                collected   = 0

        elif state == STATE_TRAINING:
            if key == ord('n'):
                state       = STATE_ENTER_LABEL
                label_input = ""
                train_result = None

    cap.release()
    hands.close()
    return "menu"
