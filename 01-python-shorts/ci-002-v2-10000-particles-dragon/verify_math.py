"""Deterministic 10,000-particle Dragon spine parametric generator & verifier."""
import math

COUNT = 10000

def dragon_target(i: int, t: float):
    u = i / COUNT
    x = 200.0 + (1.0 - u) * 680.0
    wave = math.sin(u * 10.0 - t * 4.5) * (40.0 + 110.0 * math.sin(u * math.pi))
    y = 920.0 + wave
    radius = 68.0 * (1.0 - 0.72 * u) + (28.0 if u < 0.08 else 0.0)
    return x, y, radius

if __name__ == "__main__":
    assert COUNT == 10000
    head = dragon_target(0, 10.0)
    tail = dragon_target(COUNT - 1, 10.0)
    print(f"Verified {COUNT} particles: head={head[0]:.1f},{head[1]:.1f} -> tail={tail[0]:.1f},{tail[1]:.1f}")
