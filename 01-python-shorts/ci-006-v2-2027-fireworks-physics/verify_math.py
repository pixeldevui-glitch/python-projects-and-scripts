"""Verifies ballistic mortar peak height and atmospheric drag decay for 2027 fireworks."""
import math

G = 9.81
DRAG = 0.85
v0 = 26.0
# Analytical vacuum apex vs damped numerical apex
h_vac = (v0 * v0) / (2 * G)
y, vy, dt = 0.0, v0, 0.005
while vy > 0:
    vy -= (G + DRAG * vy) * dt
    y += vy * dt
assert y < h_vac
print(f"PASS: Vacuum apex={h_vac:.2f}m vs Dragged apex={y:.2f}m")
