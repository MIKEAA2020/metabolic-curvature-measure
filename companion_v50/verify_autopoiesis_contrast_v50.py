#!/usr/bin/env python3
"""Replay the exact elementary witnesses for the v50 intervention criteria.

This checks the stated counterexamples and margin inequalities only; it is
not a verifier of biological kinetics or a proof of the general criterion.
Run from the repository root with:

    python3 companion_v50/verify_autopoiesis_contrast_v50.py
"""
from fractions import Fraction
import math


def require(condition, message):
    if not condition:
        raise AssertionError(message)


# Scalar repair-on / repair-off example.  The exact trajectory formulas are
# xS=2, xK=2 exp(-t), xR=2-(2-sqrt(2))exp(-s), and xO=sqrt(2)exp(-s).
# Use rational enclosures sqrt(2) in (7/5, 3/2) and e > 8/3 rather than
# relying on rounded floating-point values to certify the chosen margins.
sqrt2_lower = Fraction(7, 5)
sqrt2_upper = Fraction(3, 2)
e_lower = Fraction(8, 3)
loss_lower = 2 - sqrt2_upper
loss_upper = 2 - sqrt2_lower
exp_minus_one_upper = 1 / e_lower
restored_distance_upper = loss_upper * exp_minus_one_upper
gain_lower = 2 * (1 - exp_minus_one_upper)

require(sqrt2_lower**2 < 2 < sqrt2_upper**2 and
        loss_lower == Fraction(1, 2) and loss_upper == Fraction(3, 5),
        "strict rational square-root enclosure for the scalar endpoint")
# Since the preceding strict enclosure gives sqrt(2)<3/2, the true
# target loss 2-sqrt(2) is strictly greater than the declared 1/2 margin.
require(restored_distance_upper == Fraction(9, 40) and
        restored_distance_upper < Fraction(1, 4),
        "restoration remains within 1/4 over the terminal window")
require(gain_lower == Fraction(5, 4) and gain_lower > 1,
        "restoration beats continued knockout by more than the margin 1")
require(sqrt2_lower > 1,
        "the target remains above threshold 1 during knockout")
require(Fraction(1, 2) > Fraction(1, 4),
        "the terminal knockout deficit exceeds the rescue tolerance")

# Numerical spot-check at the window endpoints supplements the rational
# inequalities above; the analytic monotonicity identifies the extrema.
tk = math.log(2) / 2
xk = 2 * math.exp(-tk)
loss = 2 - xk
window = (1.0, 1.1)
restored = [loss * math.exp(-s) for s in window]
advantage = [2 * (1 - math.exp(-s)) for s in window]
require(abs(xk - math.sqrt(2)) < 1e-14 and
        max(restored) < 0.25 and min(advantage) > 1,
        "floating-point spot-check agrees with the exact margin bounds")
require(abs((2 - loss * math.exp(-1.1)) - 2) < 0.25,
        "the finite-horizon screen's terminal reference flag can pass")

# An already-returned oscillator: maximum knockout excursion is 2, but the
# knockout endpoint is exactly the sham state at 2*pi.  The former
# min-over-restoration-time rule therefore certifies no new return event.
max_excursion = math.hypot(math.cos(math.pi) - 1, math.sin(math.pi))
terminal_deviation = math.hypot(math.cos(2 * math.pi) - 1,
                                math.sin(2 * math.pi))
require(abs(max_excursion - 2) < 1e-14 and terminal_deviation < 1e-14,
        "oscillator has a nonzero excursion and zero knockout endpoint deficit")

# A nominated zero-flux redundant route leaves the vector field unchanged.
# It passes a threshold/reference screen but cannot meet a positive target
# effect or terminal-deficit margin.
sham = knockout = restored_value = continued_off = 2.0
require(sham == knockout == restored_value == continued_off > 1.0,
        "redundant-route example has zero effect and passes the endpoint")
require(abs(sham - knockout) == 0 and abs(sham - continued_off) == 0,
        "redundant-route example fails every positive causal-effect margin")

print("PASS scalar threshold-survival, adverse-effect, terminal-deficit, and sustained rescue margins")
print("PASS already-returned oscillator exposes the old minimum-time rescue loophole")
print("PASS redundant route separates a screen pass from a positive pathway effect")
print("NOTE these mathematical witnesses do not validate biological kinetics")
