"""Finite checks for *Single codegree Turan densities of 4-graphs*.
Python 3.10+, no external dependencies. Run with assertions enabled.
"""
from fractions import Fraction as Q
from itertools import combinations, product, combinations_with_replacement
from math import comb


def locally_allowed(k, colors, f, h, r):
    # k A-vertices in order, then 4-k B-vertices indexed from zero.
    if k == 3:
        return len(set(f)) == 3
    if k == 2:
        return colors[0] == colors[1] and h[0] != h[1] and h[2] != h[3]
    if k == 1:
        for i, j in combinations(range(3), 2):
            if colors[i] == colors[j] and h[i] == h[j]:
                if colors[3-i-j] != (colors[i]+1) % r:
                    return False
        return True
    raise ValueError(k)


def check_local(r, M):
    tested = accepted = 0
    counts = [0, 0, 0]
    for k in [1, 2, 3]:
        l = 4-k
        for colors in product(range(r), repeat=l):
            for labels in product(range(M), repeat=2*k*l):
                f, h = labels[:k*l], labels[k*l:]
                tested += 1
                if not locally_allowed(k, colors, f, h, r):
                    continue
                accepted += 1
                for removed in range(4):
                    a = [i for i in range(k) if i != removed]
                    b = [j for j in range(l) if k+j != removed]
                    color = None if removed < k else colors[removed-k]
                    if len(a) == 2:
                        i, j = a
                        t, = b
                        assert color in (None, colors[t])
                        counts[0] += 1
                        if f[i*l+t] == f[j*l+t]:
                            assert color == colors[t]
                            counts[1] += 1
                    if len(a) == 1:
                        t, = a
                        i, j = b
                        if colors[i] == colors[j] and h[t*l+i] == h[t*l+j]:
                            assert color == (colors[i]+1) % r
                            counts[2] += 1
    assert min(counts) > 0
    print(f"local r={r} M={M}: tested={tested}, accepted={accepted}, "
          f"weak/preserve/shift={tuple(counts)}")


def check_plane(q, r):
    # Count edges by the two parts of the cut. Distinct classes are
    # distinct copies of the nonzero vector set, including repeated labels.
    vectors = [v for v in product(range(q), repeat=2) if v != (0, 0)]
    m = len(vectors)
    n = (r+1)*m
    A, B = range(m), range(m, n)
    color = [v//m-1 for v in range(n)]
    dots = [[(x*u+y*v) % q for u, v in vectors]*(r+1) for x, y in vectors]
    degrees = [0]*(n**3)
    edges = 0

    def add(a, b, c, d):
        nonlocal edges
        edges += 1
        degrees[(a*n+b)*n+c] += 1
        degrees[(a*n+b)*n+d] += 1
        degrees[(a*n+c)*n+d] += 1
        degrees[(b*n+c)*n+d] += 1

    for a, b, c in combinations(A, 3):
        for d in B:
            if len({dots[a][d], dots[b][d], dots[c][d]}) == 3:
                add(a, b, c, d)
    for c, d in combinations(B, 2):
        if color[c] == color[d]:
            rows = [a for a in A if dots[a][c] != dots[a][d]]
            for a, b in combinations(rows, 2):
                add(a, b, c, d)
    for b, c, d in combinations(B, 3):
        i, j, k = color[b], color[c], color[d]
        for a, vals in enumerate(dots):
            u, v, w = vals[b], vals[c], vals[d]
            if i == j and u == v and k != (i+1) % r:
                continue
            if j == k and v == w and i != (j+1) % r:
                continue
            if i == k and u == w and j != (i+1) % r:
                continue
            add(a, b, c, d)

    mins = [n]*4
    counts = [0]*4
    for a, b, c in combinations(range(n), 3):
        num_B = (a >= m)+(b >= m)+(c >= m)
        deg = degrees[(a*n+b)*n+c]
        mins[num_B] = min(mins[num_B], deg)
        counts[num_B] += 1
    assert counts == [comb(m, 3-i)*comb(r*m, i) for i in range(4)]
    assert sum(degrees) == 4*edges
    assert min(mins) == mins[-1] == (q-1)*(q-2)
    print(f"plane q={q} r={r}: n={n}, edges={edges}, "
          f"triples={sum(counts)}, min AAA/AAB/ABB/BBB={tuple(mins)}")


def check_counts(R):
    checked = 0
    for r in range(2, R+1):
        for e in range(1, r):
            for values in combinations_with_replacement(range(r), e):
                n = [values.count(i) for i in range(r)]
                assert sum(max(n[i], n[i-1]) for i in range(r)) > e
                checked += 1
    print(f"splice: {checked} multiplicity vectors for 2 <= r <= {R}")


def T(r, x):
    assert 0 <= x <= Q(1, r)
    y = 1/(r+1-r*x)
    assert Q(1, r+1) <= y <= Q(1, r)
    assert 1-r*y+r*x*y == y
    return y


def check_iteration(D, steps):
    targets = {Q(a, b) for b in range(1, D+1) for a in range(1, b//2+1)}
    for y in targets:
        x = y
        maps = []
        while x and len(maps) < steps:
            r = int(1/x)
            assert r >= 2
            preimage = (r+1-1/x)/r
            assert T(r, preimage) == x
            x = preimage
            maps.append(r)
        z = Q(0)
        for r in reversed(maps):
            z = T(r, z)
        assert 0 <= y-z <= Q(1, 2**steps)
    a, b = Q(0), Q(1, 2)
    for j in range(D):
        assert (a, b) == (Q(j, j+1), Q(j+1, j+2))
        a, b = T(1, a), T(1, b)
    print(f"iteration: {len(targets)} positive reduced targets <= 1/2, "
          f"denominator <= {D}, error <= 2^-{steps}, and {D} upper intervals")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O (assertions required)")
    for r in range(1, 6):
        check_local(r, 3)
    for q, r in [(3, 2), (5, 2), (5, 3), (7, 2)]:
        check_plane(q, r)
    check_counts(10)
    check_iteration(100, 16)
    print("All finite checks passed.")
