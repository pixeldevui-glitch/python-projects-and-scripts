"""2027 New Year Wish Game (PixelDev UI) — Standalone Terminal + Live Tkinter Preview."""
import math
import random
import time
import tkinter as tk

DIGIT_STROKES = {
    '2_a': [(0.12, 0.24), (0.28, 0.08), (0.72, 0.08), (0.88, 0.26), (0.84, 0.44), (0.14, 0.92), (0.90, 0.92)],
    '0':   [(0.50, 0.08), (0.84, 0.18), (0.90, 0.50), (0.84, 0.84), (0.50, 0.92), (0.16, 0.84), (0.10, 0.50), (0.16, 0.18), (0.50, 0.08)],
    '2_b': [(0.12, 0.24), (0.28, 0.08), (0.72, 0.08), (0.88, 0.26), (0.84, 0.44), (0.14, 0.92), (0.90, 0.92)],
    '7':   [(0.12, 0.10), (0.90, 0.10), (0.36, 0.92)],
}


def sample_poly(pts, frac):
    if frac <= 0:
        return []
    segs = [math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1)]
    target = sum(segs) * min(1.0, frac)
    out = [pts[0]]
    acc = 0.0
    for i, seg_len in enumerate(segs):
        if acc + seg_len <= target:
            out.append(pts[i + 1])
            acc += seg_len
        else:
            f = (target - acc) / max(1e-6, seg_len)
            out.append((pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f))
            break
    return out


def main():
    W, H = 560, 560
    root = tk.Tk()
    root.title('PixelDev UI - 2027 Wish Game')
    cv = tk.Canvas(root, width=W, height=H, bg='#050814', highlightthickness=0)
    cv.pack()

    blocks = [[140.0, 120.0, 260.0, 220.0, '#38BDF8'], [420.0, 140.0, -240.0, 270.0, '#FDE047']]
    state = {'pts': 0, 't0': time.time(), 'expl_t': None}
    sparks = [(random.uniform(0, math.tau), random.uniform(90, 320), random.choice(['#F472B6', '#38BDF8', '#FDE047', '#4ADE80'])) for _ in range(48)]

    def tick():
        cv.delete('all')
        cv.create_rectangle(30, 50, W - 30, H - 30, outline='#38BDF8', width=3)
        if state['pts'] < 24:
            for b in blocks:
                b[0] += b[2] * 0.016
                b[1] += b[3] * 0.016
                hit = False
                if b[0] < 46 or b[0] > W - 46:
                    b[2] = -b[2]; hit = True
                if b[1] < 66 or b[1] > H - 46:
                    b[3] = -b[3]; hit = True
                if hit and state['pts'] < 24:
                    state['pts'] += 1
                cv.create_rectangle(b[0] - 14, b[1] - 14, b[0] + 14, b[1] + 14, fill=b[4], outline='#FFFFFF', width=2)
            for idx, (k, sp, col) in enumerate([('2_a', 0, '#38BDF8'), ('0', 6, '#4ADE80'), ('2_b', 12, '#FDE047'), ('7', 18, '#F472B6')]):
                prog = max(0.0, min(1.0, (state['pts'] - sp) / 6.0))
                bx0, by0, bw, bh = 80 + idx * 105, 220, 82, 135
                poly = sample_poly(DIGIT_STROKES[k], prog)
                if len(poly) >= 2:
                    flat = [coord for px, py in poly for coord in (bx0 + px * bw, by0 + py * bh)]
                    cv.create_line(*flat, fill=col, width=10, capstyle=tk.ROUND, joinstyle=tk.ROUND)
            cv.create_text(W // 2, 26, text=f"Points: {state['pts']} / 24", fill='#FDE047', font=('Consolas', 16, 'bold'))
        else:
            if state['expl_t'] is None:
                state['expl_t'] = time.time()
            et = time.time() - state['expl_t']
            if et < 1.2:
                for ang, spd, col in sparks:
                    sx, sy = W / 2 + math.cos(ang) * spd * et, H / 2 + math.sin(ang) * spd * et
                    cv.create_oval(sx - 4, sy - 4, sx + 4, sy + 4, fill=col, outline='')
            blink = int(et * 6) % 2 == 0
            cv.create_text(W // 2, 185, text='2027', fill='#FDE047' if blink else '#38BDF8', font=('Arial', 76, 'bold'))
            cv.create_text(W // 2, 255, text='HAPPY NEW YEAR!', fill='#4ADE80' if blink else '#F8FAFC', font=('Arial', 22, 'bold'))
            for fx, fy, fc in [(140, 390, '#F472B6'), (280, 420, '#38BDF8'), (420, 390, '#C084FC')]:
                s = min(1.0, et * 0.9)
                for k in range(6):
                    a = et * 0.8 + k * math.pi / 3
                    px, py = fx + math.cos(a) * 26 * s, fy + math.sin(a) * 26 * s
                    cv.create_oval(px - 14 * s, py - 14 * s, px + 14 * s, py + 14 * s, fill=fc, outline='')
                cv.create_oval(fx - 12 * s, fy - 12 * s, fx + 12 * s, fy + 12 * s, fill='#FDE047', outline='#FFFFFF')
        root.after(16, tick)

    tick()
    root.mainloop()


if __name__ == '__main__':
    main()
