"""
History Viewer
==============
Displays past session CSV logs in a scrollable OpenCV window.
"""

import cv2
import csv
import os
import numpy as np
from config import (SESSION_LOG_DIR, FRAME_WIDTH, FRAME_HEIGHT,
                    CLR_BG, CLR_PANEL, CLR_ACCENT, CLR_ACCENT2,
                    CLR_WHITE, CLR_GRAY, CLR_GOLD, CLR_YELLOW)
from ui_overlay import (draw_header, draw_footer, draw_text_center,
                        put_text, draw_rounded_rect, draw_gradient_rect)
from session_logger import SessionLogger


def load_csv(path: str):
    rows = []
    try:
        with open(path, "r", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
    except Exception:
        pass
    return rows


def run_history_mode(logger: SessionLogger) -> str:
    sessions   = logger.get_all_sessions()
    sess_idx   = 0
    scroll_off = 0
    rows       = []
    stats      = {}

    def reload():
        nonlocal rows, stats, scroll_off
        if sessions:
            path = sessions[sess_idx % len(sessions)]
            rows = load_csv(path)
            from collections import Counter
            gestures = [r.get("gesture","") for r in rows]
            counts   = Counter(gestures)
            stats    = {
                "total":  len(rows),
                "unique": len(counts),
                "top":    counts.most_common(5),
                "file":   os.path.basename(path)
            }
            scroll_off = 0

    reload()

    controls = [("A/D", "Switch Session"), ("W/S", "Scroll"),
                ("M",  "Menu"), ("Q", "Quit")]

    ROWS_PER_PAGE = 22
    ROW_H         = 24
    TABLE_TOP     = 160

    while True:
        canvas = np.full((FRAME_HEIGHT, FRAME_WIDTH, 3), CLR_BG, dtype=np.uint8)
        draw_gradient_rect(canvas, 0, 0, FRAME_WIDTH, FRAME_HEIGHT,
                           (12, 10, 25), (20, 40, 40))

        # Title
        draw_text_center(canvas, "SESSION HISTORY", FRAME_WIDTH//2, 50,
                         font_scale=1.2, color=CLR_ACCENT, thickness=2,
                         font=cv2.FONT_HERSHEY_DUPLEX)

        sess_name = stats.get("file", "No sessions") if sessions else "No sessions"
        draw_text_center(canvas, f"Session: {sess_name}  [{sess_idx+1}/{len(sessions)}]",
                         FRAME_WIDTH//2, 85, font_scale=0.5, color=CLR_GRAY)

        # Stats row
        if stats:
            sx = 40
            for label, val in [("Total", stats.get("total",0)),
                               ("Unique Signs", stats.get("unique",0))]:
                draw_rounded_rect(canvas, sx, 100, sx+160, 135, CLR_PANEL, 8)
                put_text(canvas, label, sx+8,  118, scale=0.45, color=CLR_GRAY)
                put_text(canvas, str(val), sx+8,  132, scale=0.52, color=CLR_ACCENT)
                sx += 175

            # Top signs
            put_text(canvas, "Top Signs:", sx+10, 113, scale=0.45, color=CLR_GRAY)
            for gi, (g, cnt) in enumerate(stats.get("top",[])[:5]):
                put_text(canvas, f"{g}({cnt})",
                         sx + 10 + gi * 120, 133, scale=0.45, color=CLR_GOLD)

        cv2.line(canvas, (20, TABLE_TOP - 10), (FRAME_WIDTH - 20, TABLE_TOP - 10),
                 CLR_ACCENT, 1)

        # Column headers
        if rows:
            cols  = [30, 180, 380, 530, 630, 730]
            hdrs  = ["Timestamp", "Gesture", "Category", "Source", "Conf", "Description"]
            for cx, h in zip(cols, hdrs):
                put_text(canvas, h, cx, TABLE_TOP - 5, scale=0.5,
                         color=CLR_ACCENT, thickness=1)
            cv2.line(canvas, (20, TABLE_TOP + 5), (FRAME_WIDTH - 20, TABLE_TOP + 5),
                     CLR_ACCENT, 1)

            ry = TABLE_TOP + ROW_H
            visible = rows[scroll_off: scroll_off + ROWS_PER_PAGE]
            for i, row in enumerate(visible):
                src  = row.get("source","")
                col  = CLR_ACCENT if src=="camera" else \
                       CLR_ACCENT2 if src=="image" else \
                       CLR_GOLD if src=="sentence" else CLR_YELLOW
                vals = [
                    row.get("timestamp","")[-8:],
                    row.get("gesture","")[:22],
                    row.get("category","")[:16],
                    src[:9],
                    row.get("confidence",""),
                    row.get("description","")[:35],
                ]
                for cx, v in zip(cols, vals):
                    put_text(canvas, str(v), cx, ry, scale=0.43, color=col)
                ry += ROW_H

            # Scroll indicator
            total = len(rows)
            if total > ROWS_PER_PAGE:
                sb_h = FRAME_HEIGHT - TABLE_TOP - 60
                sb_y = TABLE_TOP + int(sb_h * scroll_off / total)
                sb_bh= max(20, int(sb_h * ROWS_PER_PAGE / total))
                cv2.rectangle(canvas, (FRAME_WIDTH - 12, TABLE_TOP),
                              (FRAME_WIDTH - 6, TABLE_TOP + sb_h),
                              CLR_PANEL, -1)
                cv2.rectangle(canvas, (FRAME_WIDTH - 12, sb_y),
                              (FRAME_WIDTH - 6, sb_y + sb_bh),
                              CLR_ACCENT, -1)
        else:
            draw_text_center(canvas, "No session data found.",
                             FRAME_WIDTH//2, FRAME_HEIGHT//2,
                             font_scale=0.8, color=CLR_GRAY)

        draw_footer(canvas, controls)
        cv2.imshow("TechBridge", canvas)

        key = cv2.waitKey(40) & 0xFF
        if key == ord('q') or key == 27:
            return "quit"
        elif key == ord('m'):
            return "menu"
        elif key == 82 or key == ord('w'):  # ↑ Up
            scroll_off = max(0, scroll_off - 3)
        elif key == 84 or key == ord('s'):  # ↓ Down
            scroll_off = min(max(0, len(rows) - ROWS_PER_PAGE), scroll_off + 3)
        elif key == 83 or key == ord('d'):  # → Next session
            sess_idx = (sess_idx + 1) % max(1, len(sessions))
            reload()
        elif key == 81 or key == ord('a'):  # ← Prev session
            sess_idx = (sess_idx - 1) % max(1, len(sessions))
            reload()
