"""Exact integer SO(3) incidence-cocycle verifier.

From: external_audits/4th wave/companion paper audit/astra gluing.txt,
Part IX §16 (Exact nonabelian fixture + Minimal exact reference verifier).

All operations are exact integer arithmetic: no floating-point tolerance.
"""
from collections import deque
import json


I = ((1, 0, 0), (0, 1, 0), (0, 0, 1))


def mul(A, B):
    return tuple(
        tuple(
            sum(A[i][k] * B[k][j] for k in range(3))
            for j in range(3)
        )
        for i in range(3)
    )


def transpose(A):
    return tuple(zip(*A))


def det(A):
    a, b, c = A[0]
    d, e, f = A[1]
    g, h, i = A[2]
    return (
        a * (e * i - f * h)
        - b * (d * i - f * g)
        + c * (d * h - e * g)
    )


def check_so3(A):
    if mul(transpose(A), A) != I or det(A) != 1:
        raise ValueError("Not an exact SO(3) matrix")


def verify_incidence(vertices, edges, root):
    """edges[(i,j)] = g_ij, with both orientations supplied."""
    vertices = set(vertices)

    if root not in vertices:
        raise ValueError("Invalid root")

    adjacency = {v: [] for v in vertices}

    for (i, j), gij in edges.items():
        if i not in vertices or j not in vertices:
            raise ValueError("Unknown vertex")
        check_so3(gij)
        if edges.get((j, i)) != transpose(gij):
            raise ValueError("Inverse transition mismatch")
        adjacency[i].append(j)

    H = {root: I}
    queue = deque([root])

    while queue:
        i = queue.popleft()
        for j in adjacency[i]:
            if j not in H:
                H[j] = mul(transpose(edges[i, j]), H[i])
                queue.append(j)

    if set(H) != vertices:
        return {
            "consistent": False,
            "frames": {},
            "defects": {},
            "error": "Disconnected incidence graph",
        }

    defects = {}
    for (i, j), gij in edges.items():
        defect = mul(mul(transpose(H[i]), gij), H[j])
        if defect != I:
            defects[(i, j)] = defect

    return {
        "consistent": not defects,
        "frames": {k: list(map(list, v)) for k, v in H.items()},
        "defects": {f"{k[0]},{k[1]}": list(map(list, v)) for k, v in defects.items()},
        "defect_count": len(defects),
    }


# Frames (noncommuting SO(3) rotations)
Rx = ((1, 0, 0), (0, 0, -1), (0, 1, 0))
Ry = ((0, 0, 1), (0, 1, 0), (-1, 0, 0))

assert mul(Rx, Ry) != mul(Ry, Rx)

H = {1: I, 2: Rx, 3: Ry}

# Positive fixture: consistent transitions g_ij = H_i H_j^{-1}
edges_positive = {
    (i, j): mul(H[i], transpose(H[j]))
    for i in H
    for j in H
    if i != j
}

# Negative fixture: corrupt (3,1) and (1,3) so the fundamental-cycle product is nonidentity
edges_negative = dict(edges_positive)
edges_negative[(3, 1)] = I
edges_negative[(1, 3)] = I

positive = verify_incidence(H, edges_positive, 1)
negative = verify_incidence(H, edges_negative, 1)

assert positive["consistent"] is True
assert negative["consistent"] is False

# Gauge conjugation of consistent data: conjugate every transition
# by a global frame change K: g'_{ij} = K_i^{-1} g_{ij} K_j
# With constant K = Rx: g'_{ij} = Rx^{-1} g_{ij} Rx
K = Rx
K_inv = transpose(K)
edges_gauged_consistent = {
    k: mul(mul(K_inv, v), K) for k, v in edges_positive.items()
}
gauged_consistent = verify_incidence(H, edges_gauged_consistent, 1)
assert gauged_consistent["consistent"] is True

# Gauge conjugation of inconsistent data: apply a non-global (vertex-dependent)
# gauge transformation that does not respect the cocycle; should remain inconsistent.
# We apply a vertex-dependent gauge K_v: g'_{ij} = K_i^{-1} g_{ij} K_j
# where K_2 = Rx and K_1 = K_3 = I
edges_gauged_inconsistent = dict(edges_negative)
K = Rx
K_inv = transpose(K)
# Apply vertex-dependent gauge: only vertex 2 is transformed
for i in (1, 3):
    for j in (1, 3):
        if i != j:
            if i == 2:
                # g'_{2j} = K_2^{-1} g_{2j} K_j
                edges_gauged_inconsistent[(i, j)] = mul(mul(K_inv, edges_negative[(i, j)]), I)
            elif j == 2:
                # g'_{i2} = K_i^{-1} g_{i2} K_2
                edges_gauged_inconsistent[(i, j)] = mul(mul(I, edges_negative[(i, j)]), K)
# Also need to update the inverse edges properly
# We rebuild all edges from scratch using the gauge rule
edges_gauged_inconsistent = {}
for (i, j), gij in edges_negative.items():
    K_i = K if i == 2 else I
    K_j = K if j == 2 else I
    K_i_inv = transpose(K_i)
    edges_gauged_inconsistent[(i, j)] = mul(mul(K_i_inv, gij), K_j)
gauged_inconsistent = verify_incidence(H, edges_gauged_inconsistent, 1)
assert gauged_inconsistent["consistent"] is False

results = {
    "positive_fixture": positive,
    "negative_fixture": negative,
    "gauged_consistent": gauged_consistent,
    "gauged_inconsistent": gauged_inconsistent,
}

with open(
    "/home/amin/Downloads/metabolic-curvature-measure/metabolic companion/companion_v53_work/"
    "incidence_descent/certificates/nonabelian_positive_fixture.json",
    "w",
) as f:
    json.dump(results, f, indent=2)

print("Positive fixture consistent:", positive["consistent"])
print("Negative fixture consistent:", negative["consistent"])
print("Gauged consistent consistent:", gauged_consistent["consistent"])
print("Gauged inconsistent consistent:", gauged_inconsistent["consistent"])
print("Saved certificate to incidence_descent/certificates/nonabelian_positive_fixture.json")
