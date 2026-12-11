"""Finite mocks for the A-interface contract (B-abstract only).

These are arbitrary finite stand-ins. They carry no biological or
semantic identification.
"""
from itertools import product
from pathlib import Path
import math

ERROR_NORMALIZATION = "ERROR_NORMALIZATION"
ERROR_DESYNC = "ERROR_DESYNC"
ERROR_ZERO_OUTPUT = "ERROR_ZERO_OUTPUT"
ERROR_TYPE = "ERROR_TYPE"


def unit_arc(M, C):
    """Identity strict-feedback arc with singleton residual."""
    return {"R": ((),), "f": lambda m, r: m, "g": lambda r, c: c}


def compose(a1, a2):
    """Strict-feedback composition (R1 x R2, f2(f1 x id), g1(id x g2))."""
    R1, f1, g1 = a1["R"], a1["f"], a1["g"]
    R2, f2, g2 = a2["R"], a2["f"], a2["g"]
    R = tuple((r1, r2) for r1 in R1 for r2 in R2)
    return {
        "R": R,
        "f": lambda m, r: f2(f1(m, r[0]), r[1]),
        "g": lambda r, c2: g1(r[0], g2(r[1], c2)),
    }


def mock_arcs():
    """Seven arbitrary finite arcs on {0,1}; compatibility is identity."""
    arcs = []
    for _ in range(7):
        arcs.append({
            "R": (0, 1),
            "f": lambda m, r: m ^ r,
            "g": lambda r, c: c ^ r,
        })
    return arcs


def wcig_gibbs(q, ell, sectors):
    """Sector-wise Gibbs posterior (unconstrained worldview)."""
    if len(q) != len(ell) or any(len(s) == 0 for s in sectors):
        raise ValueError(ERROR_TYPE)
    out = [0.0] * len(q)
    for sector in sectors:
        weights = [q[i] * math.exp(ell[i]) for i in sector]
        z = sum(weights)
        mass = sum(q[i] for i in sector)
        if z <= 0:
            raise ValueError(ERROR_ZERO_OUTPUT)
        for i, w in zip(sector, weights):
            out[i] = mass * w / z
    return out


def decoder_contract(q_plus, p, K, y, q0=None, q_state=None, sync=False):
    """Posterior decoder with the contract's laws and error semantics."""
    if sync and q0 != q_state:
        return {"error": ERROR_DESYNC}
    n = len(p)
    if len(q_plus) != n or len(K) != n or any(len(row) != n for row in K):
        return {"error": ERROR_TYPE}
    output_law = [sum(p[x] * K[yy][x] for x in range(n)) for yy in range(n)]
    for yy in range(n):
        if abs(output_law[yy] - q_plus[yy]) > 1e-12:
            return {"error": ERROR_NORMALIZATION}
    if q_plus[y] == 0:
        return {"error": ERROR_ZERO_OUTPUT}
    b = [p[x] * K[y][x] / q_plus[y] for x in range(n)]
    if any(v < -1e-15 for v in b):
        return {"error": ERROR_TYPE}
    if abs(sum(b) - 1.0) > 1e-9:
        return {"error": ERROR_NORMALIZATION}
    for x in range(n):
        if K[y][x] == 0 and b[x] != 0:
            return {"error": ERROR_TYPE}
        if abs(q_plus[y] * b[x] - p[x] * K[y][x]) > 1e-9:
            return {"error": ERROR_TYPE}
    return {"posterior": b, "error": None}


def fixed_point_mock():
    states = (0, 1, 2, 3)
    F = lambda x: x // 2
    fixed = [x for x in states if F(x) == x]
    orbit = [3]
    while F(orbit[-1]) != orbit[-1]:
        orbit.append(F(orbit[-1]))
    return {"states": states, "F": F, "fixed": fixed, "orbit": orbit}


def run_acceptance_tests():
    results = []

    # AT1/AT2: totality, closure, composition, and both unit laws on finite mocks.
    states = (0, 1)
    arcs = mock_arcs()
    for arc in arcs:
        assert all(arc["f"](m, r) in states for m in states for r in states)
        assert all(arc["g"](r, c) in states for r in states for c in states)
    a6, a7 = arcs[5], arcs[6]
    comp = compose(a6, a7)
    assert len(comp["R"]) == 4
    for m, r1, r2 in product(states, repeat=3):
        assert comp["f"](m, (r1, r2)) == a7["f"](a6["f"](m, r1), r2)
    for r1, r2, c in product(states, repeat=3):
        assert comp["g"]((r1, r2), c) == a6["g"](r1, a7["g"](r2, c))
    u = unit_arc(states, states)
    for m, r in product(states, repeat=2):
        assert compose(u, a6)["f"](m, ((), r)) == a6["f"](m, r)
        assert compose(a6, u)["f"](m, (r, ())) == a6["f"](m, r)
    for r, c in product(states, repeat=2):
        assert compose(u, a6)["g"](((), r), c) == a6["g"](r, c)
        assert compose(a6, u)["g"]((r, ()), c) == a6["g"](r, c)
    results.append("AT1/AT2 finite typing, composition, and forward/backward unit laws: PASS")

    # AT3/AT7: WCIG Gibbs normalization and BA/Gibbs regression fixture.
    q = [0.5, 0.5]
    ell0 = [0.0, 0.0]
    post = wcig_gibbs(q, ell0, [[0, 1]])
    assert all(abs(post[i] - 0.5) < 1e-12 for i in range(2))
    K_id = [[1.0, 0.0], [0.0, 1.0]]
    dec = decoder_contract(post, [0.5, 0.5], K_id, 0)
    assert dec["error"] is None
    assert abs(dec["posterior"][0] - 1.0) < 1e-12
    results.append("AT3/AT7 WCIG Gibbs + identity-channel decoder: PASS")

    # Noisy-channel fixture.
    K = [[0.9, 0.1], [0.1, 0.9]]
    dec = decoder_contract(post, [0.5, 0.5], K, 1)
    assert dec["error"] is None
    assert all(abs(dec["posterior"][x] - K[1][x]) < 1e-12 for x in range(2))
    results.append("Noisy-channel decoder laws D1-D4: PASS")

    # AT4: error semantics.
    ell = [math.log(2.0), 0.0]
    q_plus = wcig_gibbs(q, ell, [[0, 1]])
    bad = decoder_contract(q_plus, [0.5, 0.5], K_id, 0)
    assert bad["error"] == ERROR_NORMALIZATION
    desync = decoder_contract(post, [0.5, 0.5], K_id, 0,
                              q0=(0.6, 0.4), q_state=(0.5, 0.5), sync=True)
    assert desync["error"] == ERROR_DESYNC
    results.append("AT4 error semantics: PASS")

    # AT5: explicit identity isomorphisms between equal finite mock carriers.
    for i in range(6):
        A_i = states
        M_next = states
        iso = lambda x: x
        inv_iso = lambda y: y
        assert all(iso(x) in M_next and inv_iso(iso(x)) == x for x in A_i)
        assert all(inv_iso(y) in A_i and iso(inv_iso(y)) == y for y in M_next)
    results.append("AT5 compatibility isomorphisms and inverses (identity mock): PASS")

    # AT6: conditional finite fixed-point theorem fixture.
    fp = fixed_point_mock()
    assert fp["fixed"] == [0]
    assert fp["orbit"] == [3, 1, 0]
    results.append("AT6 finite fixed-point mock: PASS")

    # AT8: inspect the actual bridge's conditional and non-identification guardrails.
    bridge = Path(__file__).with_name("semantic_feedback_bridge.tex").read_text()
    required_markers = (
        "conditional on the A-contract",
        "do not construct the domain maps",
        "biological or semantic state",
        "B\\_concrete",
    )
    assert all(marker in bridge for marker in required_markers)
    results.append("AT8 conditional-scope text markers present: PASS")
    return results


if __name__ == "__main__":
    for line in run_acceptance_tests():
        print(line)
