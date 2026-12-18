"""Draft verifier for V1: Bayesian inversion composes contravariantly.

    (L o K)^dagger_p = K^dagger_p o L^dagger_{Kp}

for channels K: X -> Y, L: Y -> Z and prior p on X, with the
Bayesian inverse convention

    K^dagger_p(x | y) = p(x) K(y | x) / (K p)(y).

The identity is exact for every pair of channels and every prior; this
script verifies it in exact rational arithmetic on the declared binary
channels K2, K3, K4, K6 and the BA channel at rational test points.

Status: draft verifier, not a gate artifact.
Run: python3 verify_bayes_inversion.py
"""
from fractions import Fraction as Q

# Binary channels: K[y][x] = K(output=y | input=x).
K2 = ((Q(3, 4), Q(1, 4)), (Q(1, 4), Q(3, 4)))
K3 = ((Q(2, 3), Q(1, 6)), (Q(1, 3), Q(5, 6)))
K4 = ((Q(0), Q(1)), (Q(1), Q(0)))
K6 = ((Q(9, 10), Q(1, 10)), (Q(1, 10), Q(9, 10)))


def ba_channel(q):
    p1_x0 = q / (2 - q)
    p1_x1 = 2 * q / (1 + q)
    return ((1 - p1_x0, 1 - p1_x1), (p1_x0, p1_x1))


def law(q):
    return (1 - q, q)


def marginal(K, p):
    """(K p)(y) = sum_x K[y][x] * p[x]."""
    return tuple(sum(K[y][x] * p[x] for x in range(len(p)))
                 for y in range(len(K)))


def compose(L, K):
    """(L o K)(z|x) = sum_y L[z][y] * K[y][x]."""
    return tuple(
        tuple(sum(L[z][y] * K[y][x] for y in range(len(K)))
              for x in range(len(K[0])))
        for z in range(len(L)))


def bayes_inverse(K, p):
    """K^dagger_p[x][y] = p[x] * K[y][x] / (K p)[y]; rows=x, cols=y."""
    Kp = marginal(K, p)
    return tuple(
        tuple(p[x] * K[y][x] / Kp[y] for y in range(len(K)))
        for x in range(len(p)))


def bayes_compose_inv(K, L, p):
    """K^dagger_p o L^dagger_{Kp} as channel Z -> X."""
    Kp = marginal(K, p)
    Kinv = bayes_inverse(K, p)      # rows=x, cols=y
    Linv = bayes_inverse(L, Kp)     # rows=y, cols=z
    return tuple(
        tuple(sum(Kinv[x][y] * Linv[y][z] for y in range(len(K)))
              for z in range(len(L)))
        for x in range(len(p)))


def check_pair(K, L, p):
    lhs = bayes_inverse(compose(L, K), p)
    rhs = bayes_compose_inv(K, L, p)
    assert lhs == rhs, (lhs, rhs)
    return lhs


def check_row_stochastic(B):
    """Forward channel: each row sums to 1."""
    for row in B:
        assert sum(row) == 1, row
        assert all(x >= 0 for x in row), row


def check_col_stochastic(B):
    """Bayesian inverse: each column (output y) is a posterior over x."""
    ncols = len(B[0])
    for y in range(ncols):
        col = sum(B[x][y] for x in range(len(B)))
        assert col == 1, (y, col)
        assert all(B[x][y] >= 0 for x in range(len(B))), y


def main():
    channels = {"K2": K2, "K3": K3, "K4": K4, "K6": K6}
    names = list(channels)
    pairs = 0
    for a in names:
        for b in names:
            for qi in range(1, 8):
                q = Q(qi, 8)
                p = law(q)
                K, L = channels[a], channels[b]
                check_pair(K, L, p)
                check_col_stochastic(bayes_inverse(K, p))
                pairs += 1
    ba_checks = 0
    for qi in range(1, 8):
        q = Q(qi, 8)
        p = law(q)
        BA = ba_channel(q)
        for name in names:
            K = channels[name]
            check_pair(BA, K, p)
            check_pair(K, BA, p)
            ba_checks += 2
    print(f"channel pairs checked: {pairs}, BA compositions: {ba_checks}")
    print("V1 all_passed =", True)


if __name__ == "__main__":
    main()