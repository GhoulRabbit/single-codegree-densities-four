"""Finite checks for Single codegree Turan densities of 4-graphs, version 2.
Run python check.py with assertions enabled. Uses only the Python standard library.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement as cwr, product
from math import gcd
from pathlib import Path
from runpy import run_path

A = -1


def interval(t, p, m):
    return {(t+i) % m for i in range(1, p+1)}


def successor(r):
    order = [0, *range(2, r), 1]
    return dict(zip(order, order[1:] + [0]))


def rule_many(r, p, q):
    """Return permitted edges, ignoring f on A^3 B (tested separately)."""
    phi = successor(r)
    tau = {i: (i+1) % 3 for i in range(3)} if r == 3 else {**phi, 0: 1}

    @lru_cache(None)
    def edge(marked):
        counts = Counter(i for i, t in marked)
        marks = Counter(t for i, t in marked if i == 0)
        a = counts.pop(A, 0)
        if a == 4:
            return False
        if a == 3:
            return True
        if a == 2:
            return len(counts) == 1
        if a == 1:
            if len(counts) == 1:
                return 0 in counts and len(marks) > 1
            if len(counts) == 3:
                return r >= 4
            (i, _), (j, _) = counts.most_common()
            return tau[i] == j
        if len(counts) == 4:
            return True
        if len(counts) == 1:
            return 0 in counts and max(marks.values()) <= 2
        if len(counts) == 3:
            if counts[0] == 2 and counts[1] == counts[2] == 1:
                return len(marks) == 2
            return counts[0] == counts[1] == 1 and counts[2] == 2
        (i, n), (j, _) = counts.most_common()
        if n == 2:
            if set(counts) == {0, 1}:
                return False
            if set(counts) == {0, 2}:
                return len(marks) == 1
            return True
        assert n == 3
        if phi[i] == j:
            return i != 0 or len(marks) == 1
        if (i, j) != (0, 1) or len(marks) != 2:
            return False
        (t, _), (u, _) = marks.most_common()
        return u in interval(t, p, q)
    return edge


def check_many(r, p, q, align=False):
    assert 0 <= p < q
    labels = [(i, t) for i in range(-1, r)
              for t in (range(q) if i == 0 else range(1))]
    weight = {v: (q-p if v[0] == A else 1 if v[0] == 0 else q) for v in labels}
    assert sum(weight.values()) == (r+1)*q-p
    assert 30*r > 49
    phi = successor(r)
    edge = rule_many(r, p, q)
    cases = 0
    possible, same = {}, {}
    for root in cwr(labels, 3):
        cases += 1
        colors = tuple(i for i, t in root)
        out = {v for v in labels if edge(tuple(sorted(root+(v,))))}
        if colors.count(A) == 2:  # no use of A^3 B on a fixed AAB root
            out.discard((A, 0))
        assert sum(weight[v] for v in out) >= q, (r, p, q, root, out)
        if len(set(root)) == 1 and colors[0] != A:
            assert {v[0] for v in out} == {phi[colors[0]]}
        if colors[:2] == (0, 0):
            t = root[0][1]
            if colors[2] == 1 and root[0] == root[1]:
                assert out == {(A, 0)} | {(0, v) for v in interval(t, p, q)}
            if colors[2] == 2:
                expected = {(2, 0), (0, t)} if root[0] == root[1] else {(1, 0)}
                assert out == expected
        if not align:
            continue
        # Union of all actual marked outputs, including possible A^3 B edges.
        out_colors = {v[0] for v in labels if edge(tuple(sorted(root+(v,))))}
        possible.setdefault(colors, set()).update(out_colors)
        for i, j in combinations(range(3), 2):
            if root[i] == root[j]:
                same.setdefault((colors[i], colors[3-i-j]), set()).update(out_colors)
    if align:
        check_matching(r, possible, same)
    return cases


def check_matching(r, possible, same):
    """Test the two-row constraints on arrows of a matching.
    The table is obtained from the marked patterns with p=1, q=4.
    All possibilities for the coarse outputs are present at these parameters.
    """
    colors = range(r)
    phi = successor(r)

    def out(i, j, k):
        return possible[tuple(sorted((i, j, k)))]

    def compatible(x, y):
        i, j = x
        k, l = y
        return bool(same[i, l] & out(i, j, k)) and bool(same[j, k] & out(i, j, l))

    def extend(seq):
        if len(seq) == r:
            yield tuple(j for i, j in seq)
            return
        for j in sorted(set(colors)-{b for a, b in seq}):
            arrow = (len(seq), j)
            if all(compatible(u, arrow) and compatible(arrow, u) for u in seq):
                yield from extend(seq+[arrow])

    assert set(extend([])) == ({(0, 1, 2), (1, 0, 2)} if r == 3 else {tuple(colors)})
    for i, j in product(range(-1, r), repeat=2):
        if i != j:
            assert any(not compatible((a, a), (i, j)) for a in [1, 2])
    for x, z in product(set(colors)-{1}, repeat=2):
        if compatible((x, 1), (1, z)) and compatible((1, z), (x, 1)):
            assert x == z == 0
    for i, j, k in product(range(2, r), repeat=3):
        if i != j and j != k:
            assert not (compatible((i, j), (j, k)) and compatible((j, k), (i, j)))
    if r == 3:
        assert out(0, 1, 1) == out(2, 2, 2) == {1}
        assert out(1, 1, 1) == {0}
        assert out(1, 1, 2) == {2, A}
        assert same[0, 2] == {0, 2}
    else:
        assert not compatible((3, 3), (0, 1))
    for x in colors:
        assert out(1, 1, x)-{A} == {1-x if x in (0, 1) else x}
        if r >= 4 and x not in (0, 2):
            for y in set(colors)-{x, phi[x]}:
                assert out(x, x, y) == {y}


def rule_two(p, q):
    """B marks 0..q-1 and q..2q-1; auxiliary h-labels are separate."""
    def edge(X):
        by_color = Counter(v//q for v in X)
        if len(by_color) == 2 and max(by_color.values()) != 3:
            return False
        counts = Counter(X)
        t, n = counts.most_common(1)[0]
        if n == 3:
            other = next(v for v in X if v != t)
            return other in interval(t, p, 2*q)
        return len(by_color) == 2
    return edge


def check_two(p, q):
    assert 0 <= p <= q-3
    marks = range(2*q)
    clauses = 0
    edge = rule_two(p, q)
    for R in cwr(marks, 3):
        clauses += 1
        out = {v for v in marks if edge(R+(v,))}
        C = Counter(v//q for v in R)
        if len(C) == 1:
            color = R[0]//q
            if len(set(R)) == 1:
                assert out == interval(R[0], p, 2*q)
                assert len(out)+(q-p) == q
            else:
                assert {v for v in marks if v//q != color} <= out
        else:
            i = C.most_common(1)[0][0]
            assert {v//q for v in out} == {i}
            assert len(out) >= q-1 and 2*len(out)+(q-p) >= 2*q
            rep = [v for v in R if v//q == i]
            count = sum(rep[0] != rep[1] or x != y for x, y in product(range(2), repeat=2))
            assert count >= 2
    assert 2*(q-1) >= q
    for t in marks:
        for v in interval(t, p, 2*q):
            if t//q == v//q:
                assert v > t
            else:
                assert v % q <= (t % q) - (q-p)
    return clauses



def check_edge_transitions():
    pairs = 0
    for q in range(3, 10):
        for p in range(q-2):
            edge = rule_two(p, q)
            # Sort only the old entries. New entries keep the corresponding order.
            for X in cwr(range(q), 4):
                replacements = [[u for u in range(q) if
                                 edge(X[:i]+(u,)+X[i+1:])] for i in range(4)]
                for Y in product(*replacements):
                    pairs += 1
                    if X[0] == X[3]:
                        assert min(Y) > X[0]
                    else:
                        assert X[0] == X[1] == X[2] < X[3]
                        assert Y[:3] == X[:3] and Y[3] > X[0]
    return pairs


def check_cycles():
    total = 0
    for m in range(1, 13):
        for mask in range(1, 1 << m):
            S = {t for t in range(m) if (mask >> t) & 1}
            starts = [next((t-v) % m for v in range(m) if (t-v) % m in S)
                      for t in range(m)]
            for p in range(m):
                total += 1
                overlap = Counter()
                for t, s in enumerate(starts):
                    hit = interval(s, p, m) & S
                    assert hit <= interval(t, p, m)
                    overlap.update(hit)
                assert all(v <= p for v in overlap.values())
    return total


def check_moving_marks():
    cases = 0
    for q in range(3, 10):
        assert 20*(q+1)**2 > 2*q*(4*q+2)
        assert (10*q+20)+(5*q+12)+1 < 100*q+200
        for p in range(q-2):
            for minima in product([None, *range(q)], repeat=2):
                if minima == (None, None):
                    continue
                chosen = max([i for i in range(2) if minima[i] is not None],
                             key=lambda i: minima[i])
                for i, t in enumerate(minima):
                    if t is None:
                        continue
                    cases += 1
                    outputs = interval(i*q+t, p, 2*q) & set(range((1-i)*q, (2-i)*q))
                    if i != chosen:
                        assert all(v % q < minima[chosen] for v in outputs)
                    for v in range(t, q):
                        assert outputs <= interval(i*q+v, p, 2*q)
    return cases


def check_targets(D):
    tested = depth = 0
    for b in range(2, D+1):
        for a in range(1, b):
            if gcd(a, b) != 1:
                continue
            target = Fraction(a, b)
            y = target
            n = 0
            while y >= Fraction(1, 2):
                x = 2-1/y
                assert 0 <= x < y and x.numerator < y.numerator
                y = x
                n += 1
            if y:
                r = (y.denominator-1)//y.numerator
                z = r+1-1/y
                p, q = z.numerator, z.denominator
                if r == 2:
                    p, q = 3*p, 3*q
                assert r >= 2 and 0 <= p < q and (r > 2 or q-p >= 3)
                mult = q if r > 2 else 2*q
                length = q+(r-1)*q+q-p if r > 2 else 2*q+2*(2*q-p)
                assert r*mult < length <= (r+1)*mult
                assert Fraction(mult, length) == y
            for _ in range(n):
                y = 1/(2-y)
            assert y == target
            depth = max(depth, n)
            tested += 1
    return tested, depth


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    print('Version 2, exact realization')
    favorable = sum(len(set(v)) == 3 for v in product(range(7), repeat=3))
    assert Fraction(favorable, 7**3) == Fraction(30, 49)
    print('distinct labels on A triples:', favorable, 'of', 7**3)
    print('reduced targets (denominators through 200), maximum T1 steps:',
          check_targets(200))
    n = sum(check_many(r, 1, 4, align=True) for r in range(3, 13))
    print('coarse alignment and marked roots, r = 3..12, P/Q = 1/4:', n)
    n = sum(check_many(r, p, q) for r in (3, 4, 5, 7, 11)
            for q in range(1, 9) for p in range(q))
    print('additional marked roots, r in {3,4,5,7,11}, Q = 1..8, all P:', n)
    n = sum(check_two(p, q) for q in range(3, 10) for p in range(q-2))
    print('two-color B roots, Q = 3..9:', n)
    print('permitted single-color edge transitions, Q = 3..9:',
          check_edge_transitions())
    print('nonempty supports with interval lengths, cycle orders 1..12:',
          check_cycles())
    print('variable mark minimum tests, Q = 3..9:', check_moving_marks())
    print('All finite checks of the exact argument passed.')
    print('Appendix A, version 1 checks')
    run_path(str(Path(__file__).with_name('check_appendix.py')), run_name='__main__')

