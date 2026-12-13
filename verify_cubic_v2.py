"""Corollary 5.2 in Z^4. Exhaust increasing diagonals, then all HNF residues."""
from itertools import combinations, product
from math import prod
from verify_arithmetic_flag_control import diag, flag, gram, require


def cubic_four():
    # In a coordinate flag each projected column has just its diagonal
    # coordinate left. Thus any realization has strictly increasing diagonal.
    # A positive diagonal entry cannot exceed the total index.
    admissible = [d for d in combinations(range(1, 25), 4) if prod(d) <= 24]
    require(admissible == [(1, 2, 3, 4)], "unexpected feasible diagonal")
    positions = list(combinations(range(4), 2))
    hits = set()
    for d in admissible:
        for entries in product(*(range(d[i]) for i, j in positions)):
            h = [list(row) for row in diag(*d)]
            for (i, j), x in zip(positions, entries):
                h[i][j] = x
            h = tuple(map(tuple, h))
            require(flag(gram(diag(1, 1, 1, 1), h), (0, 1, 2, 3, 4)),
                    "projected Gram check failed")
            hits.add(h)
    require(len(hits) == 12, "wrong HNF count")
    print("PASS — coordinate flag in Z^4: minimum index 24, 12 distinct HNFs")


if __name__ == "__main__":
    cubic_four()
