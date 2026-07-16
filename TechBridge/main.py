"""
TechBridge — Main Launcher
==========================
Inclusive Indian Sign Language Platform
MVJ College of Engineering | ISE Dept. | 2025-26

Authors:
  Ananya Kamath S       (1MJ23IS006)
  Gurudev S Hiremath    (1MJ23IS021)
  Hema Sathvika V       (1MJ23IS027)
  Eranna S Boodhihal    (1MJ23IS410)
Guide: Prof. Anupama P, Asst. Professor, Dept. of ISE

Run this file to start TechBridge.
"""

import cv2
import numpy as np
import sys
import os

# Ensure TechBridge package is on path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import (FRAME_WIDTH, FRAME_HEIGHT, MODE_MENU, MODE_CAMERA,
                    MODE_IMAGE, MODE_TEST, MODE_TRAIN, MODE_HISTORY)
from tts_engine import TTSEngine
from session_logger import SessionLogger
from ui_overlay import draw_menu, make_canvas


def main():
    # ── Shared services ────────────────────────────────────────────────────
    tts    = TTSEngine(rate=160)
    logger = SessionLogger()

    # ── Welcome ────────────────────────────────────────────────────────────
    tts.speak_now("Welcome to TechBridge. Indian Sign Language platform.")

    # ── Main loop ──────────────────────────────────────────────────────────
    mode = MODE_MENU
    cv2.namedWindow("TechBridge", cv2.WINDOW_NORMAL)
    cv2.resizeWindow("TechBridge", FRAME_WIDTH, FRAME_HEIGHT)

    while True:
        if mode == MODE_MENU:
            canvas = make_canvas(FRAME_HEIGHT, FRAME_WIDTH)
            draw_menu(canvas)
            cv2.imshow("TechBridge", canvas)
            key = cv2.waitKey(30) & 0xFF

            if key == ord('q') or key == 27:
                break
            elif key == ord('c'):
                tts.speak_now("Starting camera mode")
                mode = MODE_CAMERA
            elif key == ord('i'):
                tts.speak_now("Starting image upload mode")
                mode = MODE_IMAGE
            elif key == ord('t'):
                tts.speak_now("Starting test samples mode")
                mode = MODE_TEST
            elif key == ord('r'):
                tts.speak_now("Starting training mode")
                mode = MODE_TRAIN
            elif key == ord('h'):
                tts.speak_now("Opening history")
                mode = MODE_HISTORY

        elif mode == MODE_CAMERA:
            from camera_mode import run_camera_mode
            next_mode = run_camera_mode(tts, logger)
            mode = next_mode if next_mode else MODE_MENU

        elif mode == MODE_IMAGE:
            from image_mode import run_image_mode
            next_mode = run_image_mode(tts, logger)
            mode = next_mode if next_mode else MODE_MENU

        elif mode == MODE_TEST:
            from test_mode import run_test_mode
            next_mode = run_test_mode(tts, logger)
            mode = next_mode if next_mode else MODE_MENU

        elif mode == MODE_TRAIN:
            from training_mode import run_training_mode
            next_mode = run_training_mode(tts)
            mode = next_mode if next_mode else MODE_MENU

        elif mode == MODE_HISTORY:
            from history_viewer import run_history_mode
            next_mode = run_history_mode(logger)
            mode = next_mode if next_mode else MODE_MENU

        elif mode == "quit":
            break

        else:
            mode = MODE_MENU

    # ── Cleanup ────────────────────────────────────────────────────────────
    print("\n[TechBridge] Session ended.")
    stats = logger.get_session_stats()
    if stats:
        print(f"  Total gestures logged : {stats.get('total', 0)}")
        print(f"  Unique signs used     : {stats.get('unique', 0)}")
        print(f"  Session saved to      : session_logs/{stats.get('file','')}")
    cv2.destroyAllWindows()
    tts.speak_now("Thank you for using TechBridge. Goodbye.")
    import time; time.sleep(1.5)


if __name__ == "__main__":
    main()
