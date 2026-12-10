"""Check rook-tour polynomials by restricted-growth recursion and plain walks."""
from collections import Counter
from functools import lru_cache


def patterns(n):
    counts = [Counter() for _ in range(n+1)]
    used = {(0,0)}

    def visit(u,v,r,s):
        counts[len(used)][r,s] += 1
        if len(used) == n:
            return
        for i in range(r+1):
            if (i,v) not in used:
                used.add((i,v))
                visit(i,v,max(i+1,r),s)
                used.remove((i,v))
        for j in range(s+1):
            if (u,j) not in used:
                used.add((u,j))
                visit(u,j,r,max(j+1,s))
                used.remove((u,j))

    visit(0,0,1,1)
    return counts


def falling(r):
    p = [1]
    for a in range(r):
        p = [u-a*v for u,v in zip([0]+p,p+[0])]
    return p


def expand(tab):
    coeff = [0]*(max(r+s for r,s in tab)+1)
    for (r,s),mult in tab.items():
        for i,x in enumerate(falling(r)):
            for j,y in enumerate(falling(s)):
                coeff[i+j] += mult*x*y
    return coeff


def direct(k,q):
    moves = [tuple(j for j in range(k*k) if (i%k == j%k) != (i//k == j//k))
             for i in range(k*k)]

    @lru_cache(None)
    def rec(at,used):
        if used.bit_count() == q:
            return 1
        return sum(rec(j,used | (1 << j)) for j in moves[at] if not used >> j & 1)
    return sum(rec(i,1 << i) for i in range(k*k))


def main():
    expected = [
        [1], [-2,2], [6,-10,4], [-22,48,-34,8], [92,-238,228,-98,16],
        [-428,1234,-1426,846,-258,32],
        [2224,-6788,8770,-6346,2718,-642,64],
        [-13252,40894,-55218,44586,-23556,7956,-1538,128]
    ]
    tabs = patterns(9)
    for n in range(1,10):
        p = expand(tabs[n])
        assert p[-1] == 2**(n-1)
        assert p[-2] == -(n-2)*2**n-2
        if n<=8:
            assert p == [0,0]+expected[n-1]
        for k in range(1,5):
            assert direct(k,n) == sum(x*k**i for i,x in enumerate(p))
        print(f"n={n}, total patterns={sum(tabs[n].values())}, coefficients={p[2:]}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    main()
