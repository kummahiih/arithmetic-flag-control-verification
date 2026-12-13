#!/usr/bin/env python3
"""Independent exact controls for the arithmetic flag proofreading round."""
from fractions import Fraction as F
from itertools import product


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def form(c, x, y):
    return sum(x[i] * c[i][j] * y[j]
               for i in range(len(x)) for j in range(len(y)))


def coordinate_checks():
    # A rational, nondiagonal metric and its exact inverse.
    c = ((F(2), F(1)), (F(1), F(3)))
    b = ((F(3, 5), F(-1, 5)), (F(-1, 5), F(2, 5)))
    # Grade-two compound of diag(1/4, 2, 3), in order 12,13,23.
    compound = ((F(1, 2), 0, 0), (0, F(3, 4), 0), (0, 0, 6))
    compound_inv = ((2, 0, 0), (0, F(4, 3), 0), (0, 0, F(1, 6)))
    count = 0
    for g, inv in ((c, b), (compound, compound_inv)):
        n = len(g)
        for j in range(n):
            dual = tuple(inv[i][j] for i in range(n))
            require(form(g, dual, dual) == inv[j][j], "dual norm")
            for w in product(range(-2, 3), repeat=n):
                require(form(g, w, dual) == w[j], "coordinate functional")
                require(w[j] ** 2 <= form(g, w, w) * inv[j][j],
                        "inverse Gram coordinate bound")
                count += 1
    # The direct Gram diagonal is not a valid general upper bound.
    g = ((F(1, 4), 0), (0, 1))
    w = (1, 0)
    require(w[0] ** 2 > form(g, w, w) * g[0][0],
            "counterexample to direct Gram diagonal")
    require(w[0] ** 2 == form(g, w, w) * 4, "inverse diagonal equality")
    print("Inverse-coordinate identities and bounds:", count, "checks")


def plane_checks():
    for m, witnesses in ((3, (0, 1, -1)), (4, (0, 1, 2, -1))):
        for shear, x in enumerate(witnesses):
            require((x - shear) % m == 0, "witness membership")
            q = x*x + 4
            if (m, shear) == (4, 2):
                require(q == 8, "winning shear equality")
                # Outside the finite box |x| <= 3, |y| <= 1,
                # x^2 + 4y^2 >= 16. Test every nonzero point inside.
                lengths = [x0*x0 + 4*y*y
                           for x0, y in product(range(-3, 4), range(-1, 2))
                           if (x0 or y) and (x0-2*y) % 4 == 0]
                require(min(lengths) == 8, "exact shortest squared length")
            else:
                require(q in (4, 5) and q < 2*m, "strict instability witness")
    print("Planar short vectors: all seven shear witnesses checked")


def normalization_checks():
    # D = 8, r = 3: mu^2 = D^(1/r) = 2.
    require(2**3 == 8, "rank-three normalized squared covolume")
    # mu = sqrt(2), whose sixth power is D. Check with exact powers.
    require(2**(6//2) == 8, "rank-three multiplicative slope")
    # Comparing a first block (rank 3, D=8) with a line (D=d^2).
    require(not 8 < 1**6 and 8 < 2**6, "strict adjacent slope threshold")
    # Square lattice target: k^4*a^2 < m^2*D, a=D=1.
    counts = [sum(k for k in range(1, m+1) if m % k == 0 and k**4 < m*m)
              for m in (1, 2)]
    require(counts == [0, 1], "strict equality boundary")
    print("Rank normalization and strict equality boundary: checked")


if __name__ == "__main__":
    coordinate_checks()
    plane_checks()
    normalization_checks()
    print("PASS — supplementary finite review controls")
