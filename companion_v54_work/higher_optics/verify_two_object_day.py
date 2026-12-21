from itertools import product




def check_order_sensitive():
    """Verify tensor-order sensitivity: reversing arguments changes results."""
    for X, Y in [(E[0], E[1]), (E[1], E[0]), (E[2], E[3]), (E[3], E[2])]:
        assert optic_coend(X, Y) != optic_coend(Y, X),             "optic_coend should detect tensor-order failure"
        assert direct_day(X, Y) != direct_day(Y, X),             "direct_day should detect tensor-order failure"
    return True
def require(condition, message):
    if not condition:
        raise AssertionError(message)


V = (0, 1)
E = tuple(product(V, repeat=2))
UNIT = (1, 1)


def hom(x, y):
    # An arrow is represented by its typed endpoints.
    return {(x, y)} if x <= y else set()


def compose(f, g):
    # f after g
    require(g[1] == f[0], ("bad composition", f, g))
    return (g[0], f[1])


def tensor(x, y):
    return min(x, y)


def etensor(x, y):
    return (
        tensor(x[0], y[0]),
        tensor(x[1], y[1]),
    )


def e_le(x, y):
    # E = V^op x V
    return y[0] <= x[0] and x[1] <= y[1]


def A(x):
    M, C = x
    return hom(C, M)


def presheaf_action(x, y, u):
    # x -> y in E; A(y) -> A(x).
    require(e_le(x, y), ("no E arrow", x, y))
    require(u in A(y), ("bad presheaf input", x, y, u))

    M, C = x
    Mp, Cp = y

    f = (Mp, M)
    g = (C, Cp)

    out = compose(f, compose(u, g))

    require(out in A(x), ("bad presheaf output", out))
    return out


def check_variance():
    arrows = 0
    composites = 0
    asymmetric = 0

    for x, y in product(E, repeat=2):
        if not e_le(x, y):
            continue

        arrows += 1

        for u in A(y):
            out = presheaf_action(x, y, u)
            require(out in A(x), "presheaf direction")

            if x == y:
                require(out == u, "identity law")

        if A(x) and not A(y):
            asymmetric += 1

            # Reversed action would require a map from
            # a nonempty set to the empty set.
            require(
                len(A(x)) > 0 and len(A(y)) == 0,
                "missing variance witness"
            )

    for x, y, z in product(E, repeat=3):
        if not (e_le(x, y) and e_le(y, z)):
            continue

        require(e_le(x, z), "E composition")

        for u in A(z):
            direct = presheaf_action(x, z, u)

            iterated = presheaf_action(
                x, y,
                presheaf_action(y, z, u)
            )

            require(
                direct == iterated,
                ("contravariant composition", x, y, z)
            )

            composites += 1

    require(arrows == 9, ("E arrow count", arrows))
    require(asymmetric > 0, "variance negative control absent")
    require(composites > 0, "no nonempty composition tests")

    return arrows, composites, asymmetric


def components(vertices, related):
    vertices = list(vertices)
    remaining = set(vertices)
    output = []

    while remaining:
        seed = remaining.pop()
        block = {seed}
        work = [seed]

        while work:
            x = work.pop()

            for y in list(remaining):
                if related(x, y) or related(y, x):
                    remaining.remove(y)
                    block.add(y)
                    work.append(y)

        output.append(frozenset(block))

    return output


def optic_representatives(X, Y):
    M, C = X
    Mp, Cp = Y

    return {
        R for R in V
        if tensor(M, R) <= Mp
        and Cp <= tensor(C, R)
    }


def optic_coend(X, Y):
    reps = optic_representatives(X, Y)

    # In this thin category, a relation exists along
    # R -> S precisely when both representatives exist
    # and R <= S.
    return components(reps, lambda R, S: R <= S)


def direct_day(X, Y):
    # Direct, unreduced Day convolution:
    # integral^(a,b) E(a,X) x A(b) x E(Y,a tensor b)
    reps = {
        (a, b)
        for a, b in product(E, repeat=2)
        if e_le(a, X)
        and A(b)
        and e_le(Y, etensor(a, b))
    }

    def related(left, right):
        a, b = left
        ap, bp = right
        return e_le(a, ap) and e_le(b, bp)

    return components(reps, related)


def normal_form(X, Y):
    M, C = X
    Mp, Cp = Y

    return int(
        tensor(M, Cp) <= Mp
        and Cp <= C
    )


def check_day():
    pairs = 0
    genuine_quotients = 0
    false_reduction_witnesses = 0

    for X, Y in product(E, repeat=2):
        optic = optic_coend(X, Y)
        day = direct_day(X, Y)
        normal = normal_form(X, Y)

        require(
            len(optic) == len(day) == normal,
            ("Day/optic mismatch", X, Y, optic, day, normal)
        )

        if len(optic_representatives(X, Y)) > len(optic):
            genuine_quotients += 1

        # Incorrect old formula would evaluate A(Y tensor X).
        false_formula = len(A(etensor(Y, X)))

        if false_formula != len(day):
            false_reduction_witnesses += 1

        pairs += 1

    require(pairs == 16, "interface-pair count")
    require(genuine_quotients > 0, "no genuine coend quotient")
    require(
        false_reduction_witnesses > 0,
        "false Day formula not distinguished"
    )

    # Explicit quotient witness.
    X = (0, 0)
    Y = (0, 0)

    require(
        optic_representatives(X, Y) == {0, 1},
        "expected two residual representatives"
    )

    require(
        len(optic_coend(X, Y)) == 1,
        "residual arrow must identify representatives"
    )

    return pairs, genuine_quotients, false_reduction_witnesses


if __name__ == "__main__":
    print("Variance:", check_variance())
    print("Day comparison:", check_day())
    print("Order-sensitive fixture:", check_order_sensitive())
    print("Two-object Day regression checks passed.")