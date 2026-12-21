from fractions import Fraction as Q
from itertools import product


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def compose_chain(stages, x):
    for stage in stages:
        x = stage(x)
    return x


def test_cyclic_equalizer():
    # All pairs of maps on a two-element carrier.
    X = (0, 1)
    maps = list(product(X, repeat=2))

    for f, g in product(maps, repeat=2):
        cyclic = {
            (x, y)
            for x, y in product(X, repeat=2)
            if y == f[x] and x == g[y]
        }

        fixed = {
            x for x in X
            if g[f[x]] == x
        }

        reconstructed = {
            (x, f[x]) for x in fixed
        }

        require(
            reconstructed == cyclic,
            ("cyclic equalizer failure", f, g)
        )


def test_weak_residual_failure():
    def E(x):
        return (x, 0)

    def P(d):
        return d[0]

    def A1(d):
        x, h = d
        return (x, 1)

    def A2(d):
        x, h = d
        return (x ^ h, h)

    for x in (0, 1):
        require(P(A1(E(x))) == x, "weak stage one")
        require(P(A2(E(x))) == x, "weak stage two")

        require(
            P(A2(A1(E(x)))) == 1-x,
            "weak condition unexpectedly composed"
        )


def test_extra_fixed_points():
    # Strong commuting squares alone do not eliminate
    # fixed points outside the embedded image.
    D = tuple(product((0, 1), repeat=2))

    def E(x):
        return (x, 0)

    def A(d):
        return d

    embedded = {E(x) for x in (0, 1)}
    fixed = {d for d in D if A(d) == d}

    require(
        embedded < fixed,
        "extra fixed-point negative control"
    )


def test_transverse_contraction():
    # Observable F(x) = x/2.
    # Hidden dynamics h -> h/2.
    # Off-image hidden state may affect the observable.
    def E(x):
        return (x, Q(0))

    def P(d):
        return d[0]

    def F(x):
        return x/2

    def A(d):
        x, h = d
        return (x/2 + h/4, h/2)

    def defect(d):
        return abs(d[1])

    samples = [Q(i, 8) for i in range(-8, 9)]

    for x in samples:
        require(A(E(x)) == E(F(x)), "strong square")
        require(P(E(x)) == x, "section/retraction")

    for x, h in product(samples, repeat=2):
        d = (x, h)

        require(
            defect(A(d)) == defect(d)/2,
            "transverse contraction"
        )

        for k in range(1, 6):
            out = d

            for _ in range(k):
                out = A(out)

            require(
                defect(out) == defect(d)/2**k,
                "iterated defect"
            )

            if out == d:
                require(
                    d == (Q(0), Q(0)),
                    "spurious periodic point"
                )


def test_metric_controls():
    # Bounded-image formula for F(x)=x/2 on [0,1].
    lo, hi = Q(0), Q(1)

    for n in range(21):
        require(
            (lo, hi) == (Q(0), Q(1, 2**n)),
            ("bounded image", n)
        )
        lo, hi = lo/2, hi/2

    # Explicit preimages on the unbounded carrier.
    for x in [Q(-7), Q(0), Q(3, 5), Q(11)]:
        for n in range(15):
            preimage = (2**n)*x
            image = preimage

            for _ in range(n):
                image /= 2

            require(
                image == x,
                ("unbounded preimage failure", x, n)
            )


if __name__ == "__main__":
    test_cyclic_equalizer()
    test_weak_residual_failure()
    test_extra_fixed_points()
    test_transverse_contraction()
    test_metric_controls()

    print("R6 hidden-residual regression checks passed.")