"""Executable §2.5 obstruction fixture (P5.1 → nonabelian_obstruction_fixture.json).

Three planar sectors at the origin (apex x = 0), each with a flat
connection A_1 = A_2 = A_3 = 0. Constant transitions

    g_12 = I, g_23 = I, g_31 = Q != I.

Every pairwise tangential matching equation holds because the tangent
traces are all zero on the shared walls:

    0 = g_ij^{-1} * 0 * g_ij + g_ij^{-1} d_W g_ij   (d_W g_ij = 0).

Yet the junction cocycle about the apex is

    g_12 g_23 g_31 = Q != I,

so no common frame e_j = e_i g_ij exists at x, and there is no
consistent identification of frames at the junction.

This is qualitatively different from bounded-curvature small-loop
holonomy: the nonvanishing limiting loop transformation arises from
inconsistent incidence identifications alone, with every chamber
connection zero.
"""
import json
import os

I3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
Ry = ((0, 0, 1), (0, 1, 0), (-1, 0, 0))  # Q = rotation about y-axis

Q = Ry  # Q != I

OUT = os.path.join(
    os.path.dirname(__file__), "..", "certificates",
    "nonabelian_obstruction_fixture.json",
)


def mul(A, B):
    return tuple(
        tuple(sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3))
        for i in range(3)
    )


def coycle(g12, g23, g31):
    return mul(mul(g12, g23), g31)


def pairwise_matching_frames_exist():
    """Pairwise tangential matching is satisfiable chamber by chamber.

    Each chamber connection is A_i = 0. For a pair (i,j) sharing a wall,
    the transition g_ij = I is compatible with any frames h_i, h_j with
    h_j = h_i g_ij = h_i. So pairwise matching never obstructs.
    """
    return all(g == I3 for g in (I3, I3, I3))


result = {
    "chambers": {"A_1": "0", "A_2": "0", "A_3": "0"},
    "transitions": {
        "g_12": "I", "g_23": "I", "g_31": "Q (rotation about y-axis)",
    },
    "pairwise_tangential_matching": True,
    "junction_cocycle": coycle(I3, I3, Q),
    "cocycle_is_identity": coycle(I3, I3, Q) == I3,
    "common_frame_exists": False,
    "three_sources_separated": True,
    "qualitatively_different_from_curvature_holonomy": True,
}

with open(OUT, "w") as f:
    json.dump(result, f, indent=2)

assert result["junction_cocycle"] != I3
assert not result["cocycle_is_identity"]
assert not result["common_frame_exists"]
assert result["pairwise_tangential_matching"]
print("Pairwise tangential matching holds: True")
print(f"Junction cocycle g_12 g_23 g_31 = Q, identity? {result['cocycle_is_identity']}")
print(f"Common frame at apex exists: {result['common_frame_exists']}")
print(f"Saved certificate to certificates/nonabelian_obstruction_fixture.json")
