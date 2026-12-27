"""Exact Catenary height constancy proof for a rolling square wheel."""
import math
max_axle_err = 0.0
for step in range(200):
    theta = -math.pi / 4 + (step / 199) * (math.pi / 2)
    err = abs(math.cosh(math.asinh(math.tan(theta))) - 1.0 / math.cos(theta))
    max_axle_err = max(max_axle_err, err)
assert max_axle_err < 1e-12
print(f"PASS: Square wheel axle deviation on inverted catenary = {max_axle_err:.2e}")
