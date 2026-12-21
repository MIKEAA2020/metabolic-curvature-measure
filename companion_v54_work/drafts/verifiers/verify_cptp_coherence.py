from fractions import Fraction as Q
from functools import reduce
from operator import mul


def require(condition, message):
    if not condition:
        raise AssertionError(message)


LO = Q(1, 8)
HI = Q(7, 8)


def check_choi(a, b, u, v):
    require(0 <= a <= 1, "invalid a")
    require(0 <= b <= 1, "invalid b")

    # Exact positivity of both 2x2 Choi blocks.
    require(
        (1-a)*b - u*u >= 0,
        ("first Choi block", a, b, u)
    )
    require(
        a*(1-b) - v*v >= 0,
        ("second Choi block", a, b, v)
    )

    # Output partial trace.
    require((1-a)+a == 1, "trace column 0")
    require((1-b)+b == 1, "trace column 1")

    return u + v


def t5(q):
    return (q/(2-q) + 2*q/(1+q))/2


def ba_parameters(q):
    a = q/(2*(1+q))
    b = 1-(1-q)/(2*(2-q))
    return a, b


def population(a, b, q):
    return (1-q)*a + q*b


def stage_data(q4):
    a5, b5 = ba_parameters(q4)

    return [
        (Q(0), Q(1), Q(1), Q(0)),
        (Q(1,4), Q(3,4), Q(3,4), Q(1,4)),
        (Q(1,3), Q(5,6), Q(7,10), Q(1,20)),
        (Q(1), Q(0), Q(0), Q(1)),
        (a5, b5, Q(2,3), Q(0)),
        (Q(1,10), Q(9,10), Q(9,10), Q(1,10)),
        (Q(1,4), Q(3,4), Q(3,4), Q(1,4)),
    ]


def scalar_stages(q):
    xs = [q]

    xs.append(xs[-1])
    xs.append(Q(1,4) + xs[-1]/2)
    xs.append(Q(1,3) + xs[-1]/2)
    xs.append(1-xs[-1])
    xs.append(t5(xs[-1]))
    xs.append(Q(1,10) + Q(4,5)*xs[-1])
    xs.append(Q(1,4) + xs[-1]/2)

    return xs


def check_cycle(q):
    xs = scalar_stages(q)
    stages = stage_data(xs[4])

    multipliers = []

    for i, (a,b,u,v) in enumerate(stages):
        eta = check_choi(a,b,u,v)
        multipliers.append(eta)

        require(
            population(a,b,xs[i]) == xs[i+1],
            ("incorrect population", i+1, q)
        )

    require(
        reduce(mul, multipliers, Q(1)) == Q(1,2),
        ("incorrect total coherence", q)
    )

    for c0 in (Q(0), Q(1,8), -Q(1,8), Q(1,4)):
        if c0*c0 > q*(1-q):
            continue

        c = c0

        for i, eta in enumerate(multipliers):
            c *= eta

            require(
                c*c <= xs[i+1]*(1-xs[i+1]),
                ("intermediate positivity", i+1, q, c0)
            )

        require(c == c0/2, "incorrect coherence output")


def check_uniform_ba_bound():
    # Monotonicity of a and b is proved analytically.
    a_hi, _ = ba_parameters(HI)
    _, b_lo = ba_parameters(LO)

    require(a_hi == Q(7,30), "a endpoint")
    require(b_lo == Q(23,30), "b endpoint")

    require(
        (1-a_hi)*b_lo == Q(529,900),
        "uniform BA Choi bound"
    )

    require(
        Q(529,900) > Q(4,9),
        "BA coherence margin"
    )


def check_negative_controls():
    rejected = False

    try:
        check_choi(Q(1,3), Q(5,6), Q(1), Q(0))
    except AssertionError:
        rejected = True

    require(rejected, "invalid stage-three Choi accepted")

    # Sharp stage-three capacity squared is
    # (22 + 4 sqrt(10))/36 < 1.
    # Equivalent positive rational comparison:
    # 4 sqrt(10) < 14.
    require(
        16*10 < 14*14,
        "stage-three capacity must be strictly below one"
    )

    # The BA map must not be affine.
    a = Q(1,8)
    b = Q(1,2)
    m = (a+b)/2

    require(
        2*t5(m) != t5(a)+t5(b),
        "BA unexpectedly affine on witness interval"
    )


if __name__ == "__main__":
    check_uniform_ba_bound()
    check_negative_controls()

    for i in range(65):
        q = LO + (HI-LO)*Q(i,64)
        check_cycle(q)

    print("CPTP coherence regression checks passed.")