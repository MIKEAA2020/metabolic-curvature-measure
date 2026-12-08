#!/usr/bin/env python3
"""Small independent checks supporting the completed v37 audit."""
from fractions import Fraction
from pathlib import Path
import json
import math

OUT = Path(__file__).with_name("v37_audit_verification_output.json")


def w1_uniform(x):
    import numpy as np
    x = np.sort(x)
    n = len(x)
    xs = np.concatenate(([0.0], x, [1.0]))
    total = 0.0
    for i in range(n + 1):
        a, b = xs[i], xs[i + 1]
        c = i / n
        if c <= a:
            value = (b - a) * (a + b - 2 * c) / 2
        elif c >= b:
            value = (b - a) * (2 * c - a - b) / 2
        else:
            value = (c - a) ** 2 / 2 + (b - c) ** 2 / 2
        total += value
    return total


def main():
    tv_xy = 3 - Fraction(1, 128)
    tv_convex = Fraction(7, 5) - Fraction(1, 128)
    source_constant = math.pi / 8
    corrected_constant = source_constant * math.sqrt(2 / math.pi)
    result = {
        "tv_ratio_xy_n128": str(tv_xy),
        "tv_ratio_xy_n128_float": float(tv_xy),
        "tv_ratio_convex_n128": str(tv_convex),
        "tv_ratio_convex_n128_float": float(tv_convex),
        "source_gc_constant": source_constant,
        "corrected_mean_w1_constant": corrected_constant,
        "source_to_corrected_ratio": 1 / math.sqrt(2 / math.pi),
    }

    try:
        import numpy as np
        rng = np.random.default_rng(12345)
        for n, reps in ((1000, 2000), (10000, 500)):
            vals = np.array([w1_uniform(rng.random(n)) for _ in range(reps)])
            mean = float(vals.mean() * math.sqrt(n))
            se = float(vals.std() * math.sqrt(n / reps))
            result[f"uniform_w1_sqrt_n_mean_n{n}"] = mean
            result[f"uniform_w1_sqrt_n_standard_error_n{n}"] = se
            result[f"uniform_w1_repetitions_n{n}"] = reps
    except ImportError:
        result["simulation"] = "NumPy unavailable; analytic constant only"

    OUT.write_text(json.dumps(result, indent=2) + "\n")
    print("TV ratios at n=128:", float(tv_xy), float(tv_convex))
    print("source GC constant:", source_constant)
    print("corrected mean-W1 constant:", corrected_constant)
    for key, value in result.items():
        if key.startswith("uniform_w1_sqrt_n_mean"):
            print(key, value)
    print("wrote", OUT)


if __name__ == "__main__":
    main()