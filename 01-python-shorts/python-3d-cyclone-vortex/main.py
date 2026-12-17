"""
3D Cyber Cyclone Vortex (Cyber Cyan-Violet)
Pure Python 3D Particle Simulation (Built-in Tkinter + Math, ZERO external packages!)
Run: python main.py
"""
import math
import time
import tkinter as tk

WIDTH, HEIGHT = 720, 720
COUNT = 540
MODE = "tornado_3d"
PALETTE = ["#22d3ee","#38bdf8","#818cf8","#c084fc","#f472b6"]
P_VAL = 3
Q_VAL = 5


def build_particles():
    points = []
    for i in range(COUNT):
        f = i / COUNT
        x = y = z = 0.0

        if MODE == "sphere_wave":
            phi = math.acos(1 - 2 * (i + 0.5) / COUNT)
            theta = math.pi * (1 + math.sqrt(5)) * i
            r = 165.0
            x = r * math.sin(phi) * math.cos(theta)
            y = r * math.sin(phi) * math.sin(theta)
            z = r * math.cos(phi)
        elif MODE == "torus_knot":
            t = f * math.pi * 2
            r = 115 + 48 * math.cos(Q_VAL * t)
            x = r * math.cos(P_VAL * t)
            y = r * math.sin(P_VAL * t)
            z = 55 * math.sin(Q_VAL * t)
        elif MODE == "cube_lattice":
            side = 8
            ix = i % side
            iy = (i // side) % side
            iz = (i // (side * side)) % side
            x, y, z = (ix - 3.5) * 34, (iy - 3.5) * 34, (iz - 3.5) * 34
        elif MODE == "helix_storm":
            strand = i % 2
            t = f * math.pi * 6
            x = 95 * math.cos(t + strand * math.pi)
            z = 95 * math.sin(t + strand * math.pi)
            y = (f - 0.5) * 340
        elif MODE == "galaxy_disc":
            arm = i % 4
            dist = 18 + (f ** 0.7) * 185
            ang = dist * 0.032 + arm * (math.pi / 2) + math.sin(i) * 0.25
            x = dist * math.cos(ang)
            z = dist * math.sin(ang)
            y = (math.sin(i * 19.3) * 18) * (1 - f * 0.6)
        elif MODE == "heart_3d":
            t = f * math.pi * 2
            layer = ((i % 13) - 6) * 8
            x = 10.5 * (math.sin(t) ** 3)
            y = -8.5 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 1.3
            z = layer * math.sin(t)
        elif MODE == "saturn_3d":
            if i < COUNT * 0.45:
                phi = math.acos(1 - 2 * (i + 0.5) / (COUNT * 0.45))
                th = math.pi * (1 + math.sqrt(5)) * i
                x = 88 * math.sin(phi) * math.cos(th)
                y = 88 * math.sin(phi) * math.sin(th)
                z = 88 * math.cos(phi)
            else:
                a = f * math.pi * 28
                rr = 128 + ((i % 70) / 70) * 75
                x, z, y = rr * math.cos(a), rr * math.sin(a), math.sin(i) * 4
        elif MODE == "mobius_3d":
            u = f * math.pi * 2
            v = (((i % 11) / 10) - 0.5) * 65
            x = (135 + v * math.cos(u / 2)) * math.cos(u)
            y = (135 + v * math.cos(u / 2)) * math.sin(u)
            z = v * math.sin(u / 2)
        elif MODE == "tornado_3d":
            h = (f - 0.5) * 330
            rr = 22 + (f ** 1.3) * 155
            a = f * math.pi * 18 + (i % 3) * 2.09
            x, z, y = rr * math.cos(a), rr * math.sin(a), -h
        elif MODE == "atom_orbit":
            ring = i % 4
            a = f * math.pi * 22
            rx, ry = 165 * math.cos(a), 55 * math.sin(a)
            tilt = ring * (math.pi / 4)
            x = rx * math.cos(tilt) - ry * math.sin(tilt)
            y = rx * math.sin(tilt) + ry * math.cos(tilt)
            z = 120 * math.sin(a + ring)
        elif MODE == "lissajous_3d":
            t = f * math.pi * 2
            x = 160 * math.sin(3 * t + 0.5)
            y = 160 * math.sin(4 * t)
            z = 160 * math.sin(5 * t + 1.1)
        elif MODE == "cone_spiral":
            ang = i * 2.39996
            r = 10 + f * 165
            x, z, y = r * math.cos(ang), r * math.sin(ang), (f - 0.5) * 310
        elif MODE == "dna_lattice":
            t = f * math.pi * 5
            side = 1 if i % 2 == 0 else -1
            x, z, y = side * 105 * math.cos(t), side * 105 * math.sin(t), (f - 0.5) * 330
        else:
            side = 22
            ix, iz = i % side, (i // side) % side
            x, z = (ix - 10.5) * 16, (iz - 10.5) * 16
            y = 45 * math.sin(math.hypot(x, z) * 0.06)

        points.append((x, y, z, PALETTE[i % len(PALETTE)], 1.8 + (i % 3) * 0.9, i * 0.17))
    return points


def main():
    root = tk.Tk()
    root.title("3D Cyber Cyclone Vortex (Cyber Cyan-Violet)")
    root.configure(bg="#03040a")
    canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="#03040a", highlightthickness=0)
    canvas.pack()

    particles = build_particles()
    start_time = time.perf_counter()

    def animate():
        t = time.perf_counter() - start_time
        ry = t * 0.72
        rx = 0.42 + math.sin(t * 0.55) * 0.35
        cos_ry, sin_ry = math.cos(ry), math.sin(ry)
        cos_rx, sin_rx = math.cos(rx), math.sin(rx)

        projected = []
        for bx, by, bz, color, size, phase in particles:
            wave = 1.0 + 0.08 * math.sin(t * 2.8 + phase)
            x, y, z = bx * wave, by * wave, bz * wave
            x1 = x * cos_ry - z * sin_ry
            z1 = x * sin_ry + z * cos_ry
            y2 = y * cos_rx - z1 * sin_rx
            z2 = y * sin_rx + z1 * cos_rx
            sc = 470.0 / (470.0 + z2)
            projected.append((z2, WIDTH / 2 + x1 * sc, HEIGHT / 2 + y2 * sc, max(1.2, size * sc), color))

        projected.sort(key=lambda item: item[0], reverse=True)
        canvas.delete("all")
        for _, sx, sy, r, color in projected:
            canvas.create_oval(sx - r, sy - r, sx + r, sy + r, fill=color, outline="")

        root.after(16, animate)

    animate()
    root.mainloop()


if __name__ == "__main__":
    main()
