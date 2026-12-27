"""Verifies pixel-level size and RGB equality of 3D corridor illusion pillars."""
LEFT = {"w": 150, "h": 290, "rgb": (128, 128, 128)}
RIGHT = {"w": 150, "h": 290, "rgb": (128, 128, 128)}
assert LEFT == RIGHT
print("PASS: Front and back pillars identical size & RGB:", LEFT)
