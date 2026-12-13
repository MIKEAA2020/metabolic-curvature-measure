"""
Concrete binary semantic-cycle verifier.

Scope:
    Exact rational reference realization.
    No claim of unrestricted domain equivalence.
    No claim of biological realization.

Run:
    python3 verify_semantic_cycle.py
"""

from fractions import Fraction as Q
from itertools import product
import json

ZERO = Q(0)
ONE = Q(1)
HALF = Q(1, 2)

LO = Q(1, 8)
HI = Q(7, 8)

ERROR_NORMALIZATION = "ERROR_NORMALIZATION"
ERROR_DESYNC = "ERROR_DESYNC"
ERROR_ZERO_OUTPUT = "ERROR_ZERO_OUTPUT"
ERROR_TYPE = "ERROR_TYPE"


def law(q):
    return (ONE - q, q)


def valid_law(p):
    return (
        len(p) > 0
        and all(x >= 0 for x in p)
        and sum(p, ZERO) == ONE
    )


def valid_channel(K, nx):
    return (
        len(K) > 0
        and all(len(row) == nx for row in K)
        and all(k >= 0 for row in K for k in row)
        and all(
            sum(K[y][x] for y in range(len(K))) == ONE
            for x in range(nx)
        )
    )


def marginal(K, p):
    return tuple(
        sum(K[y][x] * p[x] for x in range(len(p)))
        for y in range(len(K))
    )


def pullback(K, h):
    return tuple(
        sum(K[y][x] * h[y] for y in range(len(K)))
        for x in range(len(K[0]))
    )


def pairing(p, h):
    return sum(x * y for x, y in zip(p, h))


def posterior(p, K, qplus, q0=None, state=None):
    if q0 is not None and q0 != state:
        return ERROR_DESYNC

    if not valid_law(p):
        return ERROR_TYPE

    if not valid_channel(K, len(p)):
        return ERROR_TYPE

    if len(qplus) != len(K):
        return ERROR_TYPE

    if not valid_law(qplus):
        return ERROR_TYPE

    joint = tuple(
        tuple(p[x] * K[y][x] for x in range(len(p)))
        for y in range(len(K))
    )

    # Explicit error precedence.
    for y in range(len(K)):
        if qplus[y] == ZERO and any(joint[y]):
            return ERROR_ZERO_OUTPUT

    if marginal(K, p) != qplus:
        return ERROR_NORMALIZATION

    if any(q == ZERO for q in qplus):
        return ERROR_ZERO_OUTPUT

    B = tuple(
        tuple(joint[y][x] / qplus[y]
              for y in range(len(K)))
        for x in range(len(p))
    )

    for y in range(len(K)):
        assert sum(B[x][y] for x in range(len(p))) == ONE

        for x in range(len(p)):
            assert B[x][y] >= ZERO
            assert qplus[y] * B[x][y] == joint[y][x]

            if K[y][x] == ZERO:
                assert B[x][y] == ZERO

    return B


def gibbs_weights(q, weights):
    """Weights are exp(score), represented exactly."""
    p = law(q)

    if len(weights) != 2 or any(w <= ZERO for w in weights):
        return ERROR_TYPE

    a = tuple(p[i] * weights[i] for i in range(2))
    z = sum(a, ZERO)

    return tuple(x / z for x in a)


# A-02: diagonal restriction of depolarizing channel.

K2 = (
    (Q(3, 4), Q(1, 4)),
    (Q(1, 4), Q(3, 4)),
)

# A-03: binary realization of averaged IFS.

K3 = (
    (Q(2, 3), Q(1, 6)),
    (Q(1, 3), Q(5, 6)),
)

# A-04: symmetry endpoint.

K4 = (
    (ZERO, ONE),
    (ONE, ZERO),
)

# A-06: synchronized noisy predictive channel.

K6 = (
    (Q(9, 10), Q(1, 10)),
    (Q(1, 10), Q(9, 10)),
)


def t1(q):
    # Restricted to certified closure alternatives.
    return q


def t2(q):
    return Q(1, 4) + q / 2


def t3(q):
    return Q(1, 3) + q / 2


def t4(q):
    return ONE - q


def ba_channel(q):
    p1_x0 = q / (2 - q)
    p1_x1 = 2 * q / (1 + q)

    return (
        (ONE - p1_x0, ONE - p1_x1),
        (p1_x0, p1_x1),
    )


def t5(q):
    return (
        q / (2 - q)
        + 2 * q / (1 + q)
    ) / 2


def t6(q):
    return Q(1, 10) + Q(4, 5) * q


def t7(q):
    # Endpoint policy, not the isometric transport itself.
    return Q(1, 4) + q / 2


STAGES = (t1, t2, t3, t4, t5, t6, t7)

LIPSCHITZ = (
    ONE,
    HALF,
    HALF,
    ONE,
    Q(5, 4),
    Q(4, 5),
    HALF,
)


def cycle(q):
    assert LO <= q <= HI

    for stage in STAGES:
        q = stage(q)
        assert LO <= q <= HI

    return q


def fisher_weight(q):
    return q * (ONE - q)


def transport_squared(q, r):
    return fisher_weight(r) / fisher_weight(q)


def test_fisher(q, r, s):
    a = transport_squared(q, r)

    # Isometry checked after eliminating positive square roots.
    assert a / fisher_weight(r) == ONE / fisher_weight(q)

    # Composition and inversion.
    assert (
        transport_squared(q, r) * transport_squared(r, s)
        == transport_squared(q, s)
    )
    assert a * transport_squared(r, q) == ONE

    # Unit frame transport.
    assert a * fisher_weight(q) == fisher_weight(r)


def wcig(q):
    p = law(q)
    r = marginal(K6, p)

    weights = tuple(r[i] / p[i] for i in range(2))
    update = gibbs_weights(q, weights)

    assert update == r
    assert update == law(t6(q))

    B = posterior(p, K6, update, q0=q, state=q)
    assert not isinstance(B, str)

    return update, B


def test_channel(K, p):
    assert valid_law(p)
    assert valid_channel(K, len(p))

    r = marginal(K, p)
    B = posterior(p, K, r)

    assert not isinstance(B, str)

    for h in product((ZERO, HALF, ONE), repeat=len(K)):
        assert pairing(r, h) == pairing(p, pullback(K, h))


def test_composite(q):
    update, B = wcig(q)

    r = update[1]
    s = t7(r)

    test_fisher(q, r, s)

    return r, s, B


def fixed_point_enclosure(steps=70):
    # F(q)-q is strictly decreasing:
    # F is decreasing and q is increasing.
    a, b = LO, HI

    assert cycle(a) - a >= ZERO
    assert cycle(b) - b <= ZERO

    for _ in range(steps):
        m = (a + b) / 2

        if cycle(m) - m > ZERO:
            a = m
        else:
            b = m

    assert cycle(a) - a >= ZERO
    assert cycle(b) - b <= ZERO

    return a, b


def run():
    gain = ONE

    for L in LIPSCHITZ:
        gain *= L

    assert gain == Q(1, 8)

    assert t5(LO) == Q(13, 90)
    assert t5(HI) == Q(77, 90)

    for stage in STAGES:
        for q in (LO, HI):
            assert LO <= stage(q) <= HI

    grid = [Q(i, 64) for i in range(8, 57)]

    for q in grid:
        p = law(q)

        for K in (K2, K3, K4, K6):
            test_channel(K, p)

        assert marginal(K2, p) == law(t2(q))
        assert marginal(K3, p) == law(t3(q))
        assert marginal(K4, p) == law(t4(q))

        ba = ba_channel(q)
        test_channel(ba, (HALF, HALF))
        assert marginal(ba, (HALF, HALF)) == law(t5(q))

        test_composite(q)

    # A-08 exact nontrivial fixture.

    r, s, B = test_composite(Q(1, 4))

    assert r == Q(3, 10)
    assert s == Q(2, 5)

    assert B == (
        (Q(27, 28), Q(1, 4)),
        (Q(1, 28), Q(3, 4)),
    )

    assert transport_squared(r, s) == Q(8, 7)

    # D4 failure.

    assert posterior(
        law(HALF), K6, law(Q(3, 4))
    ) == ERROR_NORMALIZATION

    # D5 failure.

    assert posterior(
        law(HALF), K6, law(HALF),
        q0=Q(1, 4), state=HALF,
    ) == ERROR_DESYNC

    # Zero output with positive joint mass.

    assert posterior(
        law(HALF), K6, (ONE, ZERO)
    ) == ERROR_ZERO_OUTPUT

    a, b = fixed_point_enclosure()

    result = {
        "scope": "binary realized semantic cycle",
        "biological_identification": False,
        "unrestricted_domain_equivalence": False,
        "project_owner_approval": False,
        "cycle_gain": str(gain),
        "fixed_point_lower": str(a),
        "fixed_point_upper": str(b),
        "enclosure_width": str(b - a),
        "wcig_fisher_fixture": {
            "input": "1/4",
            "wcig_output": "3/10",
            "fisher_endpoint": "2/5",
            "transport_squared": "8/7",
        },
        "status": "PASS",
    }

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    run()
