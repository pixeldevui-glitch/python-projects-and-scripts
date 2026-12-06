"""
Interactive Christmas Snow Globe Invitation (Pure Python + Tkinter)
Zero external libraries required!
Run: python invite_app.py
"""

import math
import random
import tkinter as tk


class ChristmasSnowGlobeApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Christmas Snow Globe Invitation | PixelDev-UI")
        self.root.geometry("540x620")
        self.root.configure(bg="#070e1a")
        self.root.resizable(False, False)

        self.is_opened = False
        self.shake_power = 0.0
        self.time_step = 0.0

        # Canvas for snow globe & tree
        self.canvas = tk.Canvas(
            root,
            width=500,
            height=360,
            bg="#070e1a",
            highlightthickness=0,
        )
        self.canvas.pack(pady=(16, 8))

        self.ornaments = []
        self.flakes = []
        self._build_scene()
        self._spawn_snowflakes(45)

        # Greeting display card
        self.card_frame = tk.Frame(
            root,
            bg="#0f172a",
            highlightbackground="#fbbf24",
            highlightthickness=1,
            padx=20,
            pady=14,
        )
        self.card_frame.pack(fill="x", padx=28, pady=8)

        self.kicker_lbl = tk.Label(
            self.card_frame,
            text="PYTHON CHRISTMAS INVITATION",
            font=("Consolas", 10, "bold"),
            fg="#38bdf8",
            bg="#0f172a",
        )
        self.kicker_lbl.pack()

        self.greeting_lbl = tk.Label(
            self.card_frame,
            text="TAP BELOW TO OPEN YOUR INVITE",
            font=("Segoe UI", 18, "bold"),
            fg="#fde047",
            bg="#0f172a",
        )
        self.greeting_lbl.pack(pady=(4, 2))

        self.sub_lbl = tk.Label(
            self.card_frame,
            text="Built with pure Python Tkinter (0 pip packages)",
            font=("Segoe UI", 10),
            fg="#cbd5e1",
            bg="#0f172a",
        )
        self.sub_lbl.pack()

        # Action Buttons
        btn_row = tk.Frame(root, bg="#070e1a")
        btn_row.pack(pady=14)

        self.open_btn = tk.Button(
            btn_row,
            text="🎁 Open Christmas Invite",
            font=("Segoe UI", 11, "bold"),
            bg="#dc2626",
            fg="#ffffff",
            activebackground="#b91c1c",
            activeforeground="#ffffff",
            relief="flat",
            padx=18,
            pady=9,
            cursor="hand2",
            command=self.open_invitation,
        )
        self.open_btn.pack(side="left", padx=8)

        self.shake_btn = tk.Button(
            btn_row,
            text="❄️ Shake Snow",
            font=("Segoe UI", 11, "bold"),
            bg="#1e293b",
            fg="#bae6fd",
            activebackground="#334155",
            activeforeground="#ffffff",
            relief="flat",
            padx=18,
            pady=9,
            cursor="hand2",
            command=self.shake_snow,
        )
        self.shake_btn.pack(side="left", padx=8)

        self._animate()

    def _build_scene(self) -> None:
        cx, cy, r = 250, 165, 130

        # Outer glass glow & sphere
        self.canvas.create_oval(
            cx - r - 6, cy - r - 6, cx + r + 6, cy + r + 6,
            outline="#1e3a5f", width=2
        )
        self.canvas.create_oval(
            cx - r, cy - r, cx + r, cy + r,
            fill="#09182e", outline="#7dd3fc", width=3
        )

        # Snow hill inside globe
        self.canvas.create_oval(
            cx - 105, cy + 55, cx + 105, cy + 125,
            fill="#e2e8f0", outline=""
        )

        # Layered pine tree
        self.canvas.create_rectangle(
            cx - 11, cy + 62, cx + 11, cy + 86,
            fill="#78350f", outline=""
        )
        tiers = [
            (cx, cy - 55, cx - 32, cy - 10, cx + 32, cy - 10, "#22c55e"),
            (cx, cy - 28, cx - 50, cy + 28, cx + 50, cy + 28, "#16a34a"),
            (cx, cy + 5, cx - 68, cy + 68, cx + 68, cy + 68, "#15803d"),
        ]
        for x1, y1, x2, y2, x3, y3, color in tiers:
            self.canvas.create_polygon(x1, y1, x2, y2, x3, y3, fill=color, outline="")

        # Golden Star Topper
        self.star_id = self.canvas.create_text(
            cx, cy - 66, text="⭐", font=("Segoe UI Emoji", 20), fill="#fde047"
        )

        # Blinking Ornaments
        ornament_coords = [
            (cx - 10, cy - 18, "#ef4444"),
            (cx + 16, cy + 4, "#fbbf24"),
            (cx - 24, cy + 26, "#38bdf8"),
            (cx + 22, cy + 42, "#f43f5e"),
            (cx - 4, cy + 50, "#fde047"),
        ]
        for ox, oy, color in ornament_coords:
            oid = self.canvas.create_oval(
                ox - 5, oy - 5, ox + 5, oy + 5, fill=color, outline=""
            )
            self.ornaments.append((oid, color))

        # Wooden & Gold Base
        self.canvas.create_rectangle(
            cx - 95, cy + 112, cx + 95, cy + 146,
            fill="#92400e", outline="#fbbf24", width=2
        )
        self.canvas.create_text(
            cx, cy + 129,
            text="DECEMBER 25 • EDITION",
            font=("Segoe UI", 9, "bold"),
            fill="#fef3c7",
        )

    def _spawn_snowflakes(self, count: int) -> None:
        cx, cy, r = 250, 165, 118
        for _ in range(count):
            angle = random.uniform(0, math.pi * 2)
            dist = random.uniform(0, r - 12)
            x = cx + math.cos(angle) * dist
            y = cy + math.sin(angle) * dist
            size = random.randint(2, 4)
            fid = self.canvas.create_oval(
                x, y, x + size, y + size, fill="#ffffff", outline=""
            )
            self.flakes.append({
                "id": fid,
                "x": x,
                "y": y,
                "speed": random.uniform(0.9, 2.2),
                "phase": random.uniform(0, math.pi * 2),
                "size": size,
            })

    def open_invitation(self) -> None:
        self.is_opened = True
        self.shake_snow()
        self.kicker_lbl.config(text="🎄 INVITATION OPENED!", fg="#4ade80")
        self.greeting_lbl.config(text="HAPPY CHRISTMAS! 🎅✨", fg="#fde047")
        self.sub_lbl.config(text="Wishing you bug-free code & cozy winter joy in 2026!")
        self.card_frame.config(bg="#17253d")
        self.kicker_lbl.config(bg="#17253d")
        self.greeting_lbl.config(bg="#17253d")
        self.sub_lbl.config(bg="#17253d")
        self.open_btn.config(text="✅ Invite Opened!", bg="#16a34a")

    def shake_snow(self) -> None:
        self.shake_power = 4.5

    def _animate(self) -> None:
        self.time_step += 0.05
        cx, cy, r = 250, 165, 118
        mult = 1.0 + self.shake_power
        self.shake_power = max(0.0, self.shake_power * 0.96)

        for flake in self.flakes:
            flake["y"] += flake["speed"] * mult
            flake["x"] += math.sin(self.time_step + flake["phase"]) * (0.9 * mult)

            dx = flake["x"] - cx
            dy = flake["y"] - cy
            if dx * dx + dy * dy > r * r or flake["y"] > cy + r - 15:
                flake["x"] = cx + random.uniform(-90, 90)
                flake["y"] = cy - random.uniform(60, 105)

            s = flake["size"]
            self.canvas.coords(
                flake["id"], flake["x"], flake["y"], flake["x"] + s, flake["y"] + s
            )

        # Blink ornaments gently
        for idx, (oid, base_color) in enumerate(self.ornaments):
            lit = math.sin(self.time_step * 2.5 + idx * 1.4) > -0.2
            self.canvas.itemconfig(oid, fill=base_color if lit else "#334155")

        self.root.after(20, self._animate)


if __name__ == "__main__":
    app_root = tk.Tk()
    ChristmasSnowGlobeApp(app_root)
    app_root.mainloop()
