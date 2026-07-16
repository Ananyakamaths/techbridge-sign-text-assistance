"""
UI Overlay
==========
Rich OpenCV-based UI rendering for TechBridge.
Dark theme, teal/purple accent, landmark skeleton, sidebar panels.
"""

import cv2
import numpy as np
import time
from config import (
    FRAME_WIDTH, FRAME_HEIGHT, SIDEBAR_W, HEADER_H, FOOTER_H,
    CLR_BG, CLR_PANEL, CLR_ACCENT, CLR_ACCENT2, CLR_WHITE, CLR_GRAY,
    CLR_WARN, CLR_SUCCESS, CLR_ERROR, CLR_YELLOW, CLR_GOLD
)
from isl_dictionary import get_info


# ─── Drawing helpers ──────────────────────────────────────────────────────────

def make_canvas(h=FRAME_HEIGHT, w=FRAME_WIDTH):
    """Create blank dark canvas."""
    canvas = np.full((h, w, 3), CLR_BG, dtype=np.uint8)
    return canvas


def draw_gradient_rect(img, x1, y1, x2, y2, color1, color2, vertical=True):
    """Draw a rectangle with a gradient fill."""
    for i in range(y1, y2) if vertical else range(x1, x2):
        t = (i - (y1 if vertical else x1)) / max(1, (y2 - y1 if vertical else x2 - x1))
        col = tuple(int(c1 * (1 - t) + c2 * t) for c1, c2 in zip(color1, color2))
        if vertical:
            cv2.line(img, (x1, i), (x2, i), col, 1)
        else:
            cv2.line(img, (i, y1), (i, y2), col, 1)


def draw_rounded_rect(img, x1, y1, x2, y2, color, radius=12, thickness=-1):
    """Draw a filled rounded rectangle."""
    cv2.rectangle(img, (x1 + radius, y1), (x2 - radius, y2), color, thickness)
    cv2.rectangle(img, (x1, y1 + radius), (x2, y2 - radius), color, thickness)
    for cx, cy in [(x1+radius, y1+radius), (x2-radius, y1+radius),
                    (x1+radius, y2-radius), (x2-radius, y2-radius)]:
        cv2.circle(img, (cx, cy), radius, color, thickness)


def draw_text_center(img, text, cx, cy, font_scale=0.7, color=CLR_WHITE,
                      thickness=1, font=cv2.FONT_HERSHEY_SIMPLEX):
    (tw, th), _ = cv2.getTextSize(text, font, font_scale, thickness)
    cv2.putText(img, text, (cx - tw//2, cy + th//2), font, font_scale, color, thickness, cv2.LINE_AA)


def put_text(img, text, x, y, scale=0.65, color=CLR_WHITE, thickness=1,
             font=cv2.FONT_HERSHEY_SIMPLEX):
    cv2.putText(img, text, (x, y), font, scale, color, thickness, cv2.LINE_AA)


def draw_landmark_skeleton(img, hand_landmarks, h, w, offset_x=0):
    """Draw MediaPipe hand skeleton on frame."""
    # Connections (MediaPipe default)
    CONNECTIONS = [
        (0,1),(1,2),(2,3),(3,4),         # thumb
        (0,5),(5,6),(6,7),(7,8),          # index
        (0,9),(9,10),(10,11),(11,12),     # middle
        (0,13),(13,14),(14,15),(15,16),   # ring
        (0,17),(17,18),(18,19),(19,20),   # pinky
        (5,9),(9,13),(13,17)              # palm
    ]
    lms = hand_landmarks.landmark
    pts = [(int(lm.x * w) + offset_x, int(lm.y * h)) for lm in lms]

    for a, b in CONNECTIONS:
        cv2.line(img, pts[a], pts[b], CLR_ACCENT, 2, cv2.LINE_AA)

    for idx, (px, py) in enumerate(pts):
        color = CLR_ACCENT2 if idx in (4, 8, 12, 16, 20) else CLR_ACCENT
        cv2.circle(img, (px, py), 5, color, -1, cv2.LINE_AA)
        cv2.circle(img, (px, py), 6, CLR_WHITE, 1, cv2.LINE_AA)


# ─── Header ───────────────────────────────────────────────────────────────────

def draw_header(img, mode_label: str, tts_on: bool, fps: float):
    H, W = img.shape[:2]
    draw_gradient_rect(img, 0, 0, W, HEADER_H,
                       (30, 20, 50), (20, 60, 50))
    # Logo / Title
    put_text(img, "TechBridge", 18, 42, scale=1.2,
             color=CLR_ACCENT, thickness=2, font=cv2.FONT_HERSHEY_DUPLEX)
    put_text(img, "ISL", 200, 42, scale=1.0, color=CLR_ACCENT2, thickness=2)
    put_text(img, "Inclusive Sign & Text Assistance", 270, 30, scale=0.52, color=CLR_GRAY)
    put_text(img, "An", 270, 50, scale=0.45, color=CLR_GRAY)
    # Mode badge
    mode_x = W - SIDEBAR_W - 200
    draw_rounded_rect(img, mode_x, 15, mode_x + 180, 55, CLR_PANEL, 8)
    draw_text_center(img, f"MODE: {mode_label.upper()}", mode_x + 90, 35,
                     font_scale=0.55, color=CLR_YELLOW, thickness=1)
    # FPS
    fps_x = W - SIDEBAR_W - 10
    put_text(img, f"FPS:{fps:4.1f}", fps_x - 80, 28, scale=0.5, color=CLR_GRAY)
    # TTS badge
    tts_color = CLR_SUCCESS if tts_on else CLR_ERROR
    tts_label = "VOICE ON" if tts_on else "VOICE OFF"
    put_text(img, tts_label, fps_x - 80, 55, scale=0.45, color=tts_color)
    # Bottom line
    cv2.line(img, (0, HEADER_H-1), (W, HEADER_H-1), CLR_ACCENT, 1)


# ─── Sidebar ──────────────────────────────────────────────────────────────────

def draw_sidebar(img, label: str, confidence: float, source: str,
                 sentence: str, word_count: int,
                 recent_log: list, flash: float = 0.0):
    H, W = img.shape[:2]
    sx = W - SIDEBAR_W

    # Sidebar background
    cv2.rectangle(img, (sx, 0), (W, H), CLR_PANEL, -1)
    cv2.line(img, (sx, 0), (sx, H), CLR_ACCENT, 2)

    y = HEADER_H + 15

    # ── Gesture Result ─────────────────────────────────────────────────────
    draw_rounded_rect(img, sx+8, y, W-8, y+130, (35, 30, 55), 10)
    cv2.rectangle(img, (sx+8, y), (sx+8+4, y+130), CLR_ACCENT2, -1)

    info = get_info(label)
    emoji_label = f"{info.get('emoji','')}"
    put_text(img, "DETECTED GESTURE", sx+20, y+22, scale=0.48, color=CLR_GRAY)

    # Large gesture label
    font_scale = 1.0 if len(label) <= 12 else 0.75
    put_text(img, label, sx+18, y+70, scale=font_scale,
             color=CLR_ACCENT, thickness=2, font=cv2.FONT_HERSHEY_DUPLEX)

    # Category + source
    cat = info.get("category", "")
    put_text(img, f"{cat}  [{source}]", sx+18, y+92, scale=0.45, color=CLR_GRAY)

    # Confidence bar
    bar_x, bar_y, bar_w, bar_h = sx+18, y+102, SIDEBAR_W-36, 12
    cv2.rectangle(img, (bar_x, bar_y), (bar_x+bar_w, bar_y+bar_h), (50,50,50), -1)
    filled = int(bar_w * min(confidence, 1.0))
    bar_col = CLR_SUCCESS if confidence > 0.75 else CLR_WARN
    if filled > 0:
        cv2.rectangle(img, (bar_x, bar_y), (bar_x+filled, bar_y+bar_h), bar_col, -1)
    put_text(img, f"{confidence*100:.0f}%", bar_x+bar_w+4, bar_y+10,
             scale=0.42, color=CLR_WHITE)

    y += 145

    # ── Description ────────────────────────────────────────────────────────
    draw_rounded_rect(img, sx+8, y, W-8, y+55, (28, 28, 45), 8)
    desc = info.get("description", "")
    # Word-wrap description into 2 lines
    words = desc.split()
    line1, line2 = "", ""
    for w_word in words:
        if len(line1) < 38:
            line1 += w_word + " "
        else:
            line2 += w_word + " "
    put_text(img, line1.strip(), sx+14, y+20, scale=0.44, color=CLR_WHITE)
    put_text(img, line2.strip(), sx+14, y+40, scale=0.44, color=CLR_GRAY)

    y += 65

    # ── Sentence Builder ───────────────────────────────────────────────────
    draw_rounded_rect(img, sx+8, y, W-8, y+100, (25, 35, 35), 8)
    cv2.rectangle(img, (sx+8, y), (sx+8+4, y+100), CLR_ACCENT, -1)
    put_text(img, "SENTENCE BUILDER", sx+20, y+18, scale=0.48, color=CLR_GRAY)
    put_text(img, f"Words: {word_count}/{20}", W-90, y+18, scale=0.42, color=CLR_GRAY)

    # Display sentence
    sent_words = sentence.split() if sentence else []
    display = sentence if sentence else "--"
    if len(display) > 38:
        display = display[-38:]  # show end of long sentence
    put_text(img, display, sx+14, y+52, scale=0.58,
             color=CLR_YELLOW if sentence else CLR_GRAY, thickness=1)
    put_text(img, "[SPACE]=Add  [ENTER]=Speak  [BKSP]=Undo  [C]=Clear",
             sx+12, y+82, scale=0.37, color=CLR_GRAY)

    y += 110

    # ── Recent Log ─────────────────────────────────────────────────────────
    draw_rounded_rect(img, sx+8, y, W-8, H-FOOTER_H-8, (22, 22, 38), 8)
    put_text(img, "RECENT LOG", sx+20, y+18, scale=0.48, color=CLR_GRAY)
    log_y = y + 36
    for row in recent_log[-6:]:
        gesture = row.get("gesture", "?")
        ts      = row.get("timestamp", "")[-8:]  # HH:MM:SS
        src     = row.get("source", "")
        col     = CLR_ACCENT if src == "camera" else CLR_ACCENT2
        put_text(img, f"{ts}  {gesture}", sx+14, log_y, scale=0.43, color=col)
        log_y += 20
        if log_y > H - FOOTER_H - 20:
            break

    # Flash overlay on detection
    if flash > 0:
        overlay = img.copy()
        alpha = min(flash, 0.35)
        cv2.rectangle(overlay, (sx, 0), (W, H), CLR_ACCENT, -1)
        cv2.addWeighted(overlay, alpha, img, 1 - alpha, 0, img)


# ─── Footer / Controls ────────────────────────────────────────────────────────

def draw_footer(img, controls: list):
    H, W = img.shape[:2]
    fy = H - FOOTER_H
    cv2.rectangle(img, (0, fy), (W, H), CLR_PANEL, -1)
    cv2.line(img, (0, fy), (W, fy), CLR_ACCENT, 1)

    sx = 12
    for key, desc in controls:
        draw_rounded_rect(img, sx, fy+12, sx+30, fy+42, CLR_ACCENT2, 6)
        draw_text_center(img, key, sx+15, fy+27, font_scale=0.5,
                         color=CLR_WHITE, thickness=1)
        put_text(img, desc, sx+36, fy+32, scale=0.42, color=CLR_GRAY)
        sx += len(desc)*8 + 55


# ─── Full-frame status overlays ───────────────────────────────────────────────

def draw_no_hand_status(img):
    H, W = img.shape[:2]
    W_main = W - SIDEBAR_W
    # Animated dots
    t = int(time.time() * 2) % 4
    dots = "." * t
    msg = f"Waiting for hand{dots}"
    draw_text_center(img, msg, W_main//2, H//2,
                     font_scale=0.9, color=CLR_GRAY, thickness=1)
    draw_text_center(img, "Hold a sign gesture in front of the camera",
                     W_main//2, H//2 + 40, font_scale=0.5, color=CLR_GRAY)


def draw_mode_banner(img, text: str, color=CLR_ACCENT):
    H, W = img.shape[:2]
    draw_rounded_rect(img, 10, HEADER_H+10, 320, HEADER_H+50, CLR_PANEL, 8)
    put_text(img, text, 20, HEADER_H+37, scale=0.65, color=color, thickness=1)


# ─── Menu Screen ──────────────────────────────────────────────────────────────

def draw_menu(img):
    H, W = img.shape[:2]
    draw_gradient_rect(img, 0, 0, W, H, (12, 10, 25), (20, 40, 40))

    # Title
    draw_text_center(img, "TECHBRIDGE", W//2, 110,
                     font_scale=2.2, color=CLR_ACCENT, thickness=3,
                     font=cv2.FONT_HERSHEY_DUPLEX)
    draw_text_center(img, "Inclusive Indian Sign Language Platform",
                     W//2, 155, font_scale=0.75, color=CLR_GRAY)
    draw_text_center(img, "MVJ College of Engineering | ISE Dept. | 2025-26",
                     W//2, 180, font_scale=0.48, color=CLR_GRAY)

    cv2.line(img, (W//4, 200), (3*W//4, 200), CLR_ACCENT, 1)

    menu_items = [
        ("C", "Camera Mode",  "Live webcam real-time gesture recognition",     CLR_ACCENT),
        ("I", "Image Upload", "Load any photo and detect gesture",              CLR_ACCENT2),
        ("T", "Test Samples", "Pre-loaded ISL sample images for demo/testing",  CLR_GOLD),
        ("R", "Train Mode",   "Record new ISL signs and retrain the model",     CLR_WARN),
        ("H", "History",      "View saved session logs",                        CLR_SUCCESS),
        ("Q", "Quit",         "Exit TechBridge",                               CLR_ERROR),
    ]

    start_y = 240
    for key, title, desc, col in menu_items:
        bx, by = W//2 - 320, start_y
        draw_rounded_rect(img, bx, by, bx+640, by+65, CLR_PANEL, 12)
        # Key badge
        draw_rounded_rect(img, bx+12, by+12, bx+52, by+52, col, 8)
        draw_text_center(img, key, bx+32, by+32, font_scale=0.9,
                         color=CLR_WHITE, thickness=2)
        # Title + desc
        put_text(img, title, bx+70, by+28, scale=0.85, color=CLR_WHITE, thickness=1,
                 font=cv2.FONT_HERSHEY_DUPLEX)
        put_text(img, desc,  bx+70, by+50, scale=0.48, color=CLR_GRAY)
        start_y += 78

    # Footer
    draw_text_center(img, "Press the KEY shown above to select a mode",
                     W//2, H-30, font_scale=0.52, color=CLR_GRAY)


# ─── History Screen ───────────────────────────────────────────────────────────

def draw_history(img, rows: list, session_file: str, stats: dict):
    H, W = img.shape[:2]
    draw_gradient_rect(img, 0, 0, W, H, (12, 10, 25), (20, 40, 40))

    draw_text_center(img, "SESSION HISTORY", W//2, 45,
                     font_scale=1.2, color=CLR_ACCENT, thickness=2,
                     font=cv2.FONT_HERSHEY_DUPLEX)
    put_text(img, f"File: {session_file}", 20, 80, scale=0.5, color=CLR_GRAY)
    put_text(img, f"Total: {stats.get('total',0)}  Unique: {stats.get('unique',0)}",
             20, 105, scale=0.52, color=CLR_WHITE)

    # Column headers
    cols = [40, 200, 360, 470, 560]
    headers = ["Time", "Gesture", "Category", "Src", "Conf"]
    cy = 140
    for cx, h in zip(cols, headers):
        put_text(img, h, cx, cy, scale=0.55, color=CLR_ACCENT, thickness=1)
    cv2.line(img, (20, cy+10), (W-20, cy+10), CLR_ACCENT, 1)

    cy += 30
    for row in rows[-25:]:
        ts   = row.get("timestamp","")[-8:]
        gest = row.get("gesture","")[:18]
        cat  = row.get("category","")[:14]
        src  = row.get("source","")[:6]
        conf = row.get("confidence","")
        vals = [ts, gest, cat, src, conf]
        col  = CLR_ACCENT if src == "camera" else CLR_ACCENT2 if src == "image" else CLR_YELLOW
        for cx, val in zip(cols, vals):
            put_text(img, str(val), cx, cy, scale=0.47, color=col)
        cy += 22
        if cy > H - 70:
            break

    # Top gestures
    top = stats.get("top", [])
    tx = W - 280
    put_text(img, "TOP GESTURES:", tx, 140, scale=0.55, color=CLR_GRAY)
    for idx, (g, cnt) in enumerate(top):
        put_text(img, f"{g}: {cnt}x", tx, 165 + idx*22, scale=0.5, color=CLR_GOLD)

    draw_text_center(img, "Press M to return to Menu | S to switch session",
                     W//2, H-25, font_scale=0.52, color=CLR_GRAY)
