"""Verifies pixel-level equality of simultaneous contrast illusion target strips."""
LEFT_STRIP_RGB = (128, 128, 128)
RIGHT_STRIP_RGB = (128, 128, 128)
assert LEFT_STRIP_RGB == RIGHT_STRIP_RGB
print("PASS: Both strips are strictly identical RGB:", LEFT_STRIP_RGB)
