import cmath
import math
from typing import List, Tuple

# Closed Mystery Owl contour points (centered near origin)
RAW_ANCHORS: List[Tuple[float, float]] = [
    (0, 185), (35, 195), (56, 178), (92, 165), (138, 125), (168, 65),
    (176, 5), (162, -52), (134, -92), (156, -138), (165, -172),
    (118, -142), (75, -138), (32, -148), (0, -144),
    (-32, -148), (-75, -138), (-118, -142), (-165, -172), (-156, -138),
    (-134, -92), (-162, -52), (-176, 5), (-168, 65), (-138, 125),
    (-92, 165), (-56, 178), (-35, 195),
]


def resample_closed_contour(anchors: List[Tuple[float, float]], count: int = 140) -> List[complex]:
    lengths = [0.0]
    total = 0.0
    m = len(anchors)
    for i in range(m):
        ax, ay = anchors[i]
        bx, by = anchors[(i + 1) % m]
        total += math.hypot(bx - ax, by - ay)
        lengths.append(total)

    pts: List[complex] = []
    for k in range(count):
        target = (k / count) * total
        seg = 0
        while seg < m - 1 and lengths[seg + 1] < target:
            seg += 1
        ax, ay = anchors[seg]
        bx, by = anchors[(seg + 1) % m]
        seg_len = lengths[seg + 1] - lengths[seg]
        u = (target - lengths[seg]) / seg_len if seg_len > 0 else 0.0
        pts.append(complex(ax + (bx - ax) * u, ay + (by - ay) * u))
    return pts


def compute_dft(samples: List[complex], max_freq: int = 24):
    n_pts = len(samples)
    coeffs = []
    for k in range(-max_freq, max_freq + 1):
        c = sum(samples[n] * cmath.exp(-2j * math.pi * k * n / n_pts) for n in range(n_pts)) / n_pts
        coeffs.append((k, abs(c), cmath.phase(c), c))
    coeffs.sort(key=lambda item: item[1], reverse=True)
    return coeffs


if __name__ == "__main__":
    contour = resample_closed_contour(RAW_ANCHORS, count=140)
    epicycles = compute_dft(contour, max_freq=24)[:28]

    print("=== Top 10 Spinning Fourier Epicycles (Mystery Owl) ===")
    for idx, (freq, amp, phase, _) in enumerate(epicycles[:10], start=1):
        print(f"#{idx:02d}  freq={freq:+3d}  radius={amp:7.2f}  phase={phase:+.3f} rad")

    print("\nTracing 12 sample points around theta = 0..2pi:")
    for step in range(12):
        theta = (step / 12) * 2 * math.pi
        z = sum(c * cmath.exp(1j * freq * theta) for freq, _, _, c in epicycles)
        print(f"  theta={theta:5.2f} -> ({z.real:+7.2f}, {z.imag:+7.2f})")
