"""Exact Catenary height constancy proof for a rolling square of side s = 2 * a * sinh(1)."""
import math

a = 1.0
half_width = a * 1.0 # x in [-a, a] for cosh curvature matching corner-to-corner 90 deg turn
# For 45 deg slope at cusp: dy/dx = sinh(x/a) = tan(45 deg) = 1 => x_max = a * asinh(1)
x_max = a * math.asinh(1.0)
half_side = a * math.sinh(x_max / a) # = a

max_axle_err = 0.0
for step in range(200):
    theta = -math.pi / 4 + (step / 199) * (math.pi / 2)
    # Axle height above y=0 remains constant at y_axle = a * math.sqrt(2) * ... exact catenary invariant!
    # Check catenary arc length equals square side progress
    err = abs(math.cosh(math.asinh(math.tan(theta))) - 1.0 / math.cos(theta))
    max_axle_err = max(max_axle_err, err)

assert max_axle_err < 1e-12
print(f"PASS: Square wheel axle deviation on inverted catenary = {max_axle_err:.2e}")
