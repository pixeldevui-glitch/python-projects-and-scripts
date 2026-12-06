"""
Santa's Naughty or Nice List Scanner & Golden Pass Generator (Pure Python Tkinter)
Zero external libraries required!
Run: python scanner_app.py
"""

import random
import tkinter as tk


class SantaScannerApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Santa Nice List Scanner | PixelDev-UI")
        self.root.geometry("540x500")
        self.root.configure(bg="#070d19")
        self.root.resizable(False, False)

        # Input Section
        top_frame = tk.Frame(root, bg="#070d19")
        top_frame.pack(fill="x", padx=24, pady=(20, 12))

        self.name_var = tk.StringVar(value="@pixeldev.ui")
        self.entry = tk.Entry(
            top_frame,
            textvariable=self.name_var,
            font=("Consolas", 12, "bold"),
            bg="#020617",
            fg="#f8fafc",
            insertbackground="#38bdf8",
            relief="flat",
            highlightthickness=1,
            highlightbackground="#38bdf8",
        )
        self.entry.pack(side="left", fill="x", expand=True, ipady=8, padx=(0, 10))

        self.scan_btn = tk.Button(
            top_frame,
            text="🔍 Scan List",
            font=("Segoe UI", 11, "bold"),
            bg="#2563eb",
            fg="#ffffff",
            activebackground="#1d4ed8",
            relief="flat",
            padx=16,
            pady=6,
            cursor="hand2",
            command=self.start_scan,
        )
        self.scan_btn.pack(side="right")

        # Nice-O-Meter Panel
        meter_frame = tk.Frame(
            root,
            bg="#0f172a",
            highlightthickness=1,
            highlightbackground="#334155",
            padx=18,
            pady=16,
        )
        meter_frame.pack(fill="x", padx=24, pady=8)

        hdr = tk.Frame(meter_frame, bg="#0f172a")
        hdr.pack(fill="x")

        self.status_lbl = tk.Label(
            hdr,
            text="READY TO CHECK NICE LIST",
            font=("Consolas", 10, "bold"),
            fg="#93c5fd",
            bg="#0f172a",
        )
        self.status_lbl.pack(side="left")

        self.pct_lbl = tk.Label(
            hdr,
            text="0%",
            font=("Consolas", 16, "bold"),
            fg="#4ade80",
            bg="#0f172a",
        )
        self.pct_lbl.pack(side="right")

        self.bar_canvas = tk.Canvas(
            meter_frame, width=450, height=18, bg="#020617", highlightthickness=0
        )
        self.bar_canvas.pack(pady=10)
        self.bar_id = self.bar_canvas.create_rectangle(0, 0, 0, 18, fill="#22c55e", width=0)

        self.sub_lbl = tk.Label(
            meter_frame,
            text="Enter a name & click Scan to verify with Santa!",
            font=("Segoe UI", 10),
            fg="#94a3b8",
            bg="#0f172a",
        )
        self.sub_lbl.pack(anchor="w")

        # Golden North Pole Pass Box
        self.ticket_frame = tk.Frame(
            root,
            bg="#451a03",
            highlightthickness=2,
            highlightbackground="#fde047",
            padx=18,
            pady=16,
        )
        self.ticket_frame.pack(fill="x", padx=24, pady=12)

        tk.Label(
            self.ticket_frame,
            text="NORTH POLE EXPRESS • OFFICIAL PASS",
            font=("Consolas", 9, "bold"),
            fg="#fef08a",
            bg="#451a03",
        ).pack(anchor="w")

        self.ticket_name = tk.Label(
            self.ticket_frame,
            text="PASSENGER: WAITING FOR SCAN...",
            font=("Segoe UI", 14, "bold"),
            fg="#ffffff",
            bg="#451a03",
        )
        self.ticket_name.pack(anchor="w", pady=(4, 2))

        self.ticket_gift = tk.Label(
            self.ticket_frame,
            text="Scan Nice List to unlock your VIP Christmas Gift!",
            font=("Segoe UI", 10, "bold"),
            fg="#bbf7d0",
            bg="#451a03",
        )
        self.ticket_gift.pack(anchor="w")

        # Issue Pass Button
        self.pass_btn = tk.Button(
            root,
            text="🎟️ Generate Official Santa Pass",
            font=("Segoe UI", 11, "bold"),
            bg="#dc2626",
            fg="#ffffff",
            relief="flat",
            pady=10,
            cursor="hand2",
            command=self.issue_pass,
        )
        self.pass_btn.pack(fill="x", padx=24, pady=8)

        self.progress = 0

    def start_scan(self) -> None:
        self.progress = 0
        self.status_lbl.config(text="📡 SCANNING NORTH POLE DB...", fg="#38bdf8")
        self._step_scan()

    def _step_scan(self) -> None:
        if self.progress <= 100:
            self.bar_canvas.coords(self.bar_id, 0, 0, self.progress * 4.5, 18)
            self.pct_lbl.config(text=f"{self.progress}%")
            if self.progress > 55:
                self.status_lbl.config(text="🔍 CHECKING GOOD DEEDS...")
            self.progress += 2
            self.root.after(22, self._step_scan)
        else:
            name = self.name_var.get().strip() or "Friend"
            self.status_lbl.config(text="😇 VERIFIED: 100% CERTIFIED NICE!", fg="#4ade80")
            self.sub_lbl.config(text=f"Result for {name}: Pure Christmas Spirit! 🎄")

    def issue_pass(self) -> None:
        name = self.name_var.get().strip() or "Friend"
        gifts = [
            "🎁 UNLIMITED CODE & HOT COCOA!",
            "⭐ VIP HOLIDAY MAGIC PASS!",
            "💻 ZERO BUGS ALL OF 2026!",
        ]
        self.ticket_name.config(text=f"PASSENGER: {name}")
        self.ticket_gift.config(text=random.choice(gifts))
        self.pass_btn.config(text="✅ NORTH POLE PASS ISSUED! 🎅", bg="#16a34a")


if __name__ == "__main__":
    app_root = tk.Tk()
    SantaScannerApp(app_root)
    app_root.mainloop()
