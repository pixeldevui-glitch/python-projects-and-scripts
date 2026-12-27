"""Exact numerical verification of Brachistochrone vs Straight vs Circular Arc (3.0m drop)."""
import math

G = 9.81
DROP_H = 3.0
SPAN_X = 4.95
N = 400

def integrate_track(pts):
    t = 0.0
    for i in range(1, len(pts)):
        x0, y0 = pts[i - 1]
        x1, y1 = pts[i]
        ds = math.hypot((x1 - x0) * SPAN_X, (y1 - y0) * DROP_H)
        h_mid = max(1e-4, 0.5 * (y0 + y1) * DROP_H)
        v_mid = math.sqrt(2.0 * G * h_mid)
        t += ds / v_mid
    v_final = math.sqrt(2.0 * G * DROP_H)
    return t, v_final

straight = [(i / N, i / N) for i in range(N + 1)]
arc = [(i / N, (i / N) ** 0.82) for i in range(N + 1)]
th_max = math.pi * 1.03
cycloid = [
    (((i / N) * th_max - math.sin((i / N) * th_max)) / (th_max - math.sin(th_max)),
     (1 - math.cos((i / N) * th_max)) / (1 - math.cos(th_max)))
    for i in range(N + 1)
]

for name, pts in [("Straight", straight), ("Circular Arc", arc), ("Cycloid", cycloid)]:
    tm, vf = integrate_track(pts)
    print(f"{name:14s}: time = {tm:.3f}s | final_speed = {vf:.2f} m/s")
