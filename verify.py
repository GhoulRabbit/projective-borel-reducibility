"""Small exact checks for the contraction, recursion, finite prefixes, witness filter and order tests."""
from fractions import Fraction
from pathlib import Path
import hashlib
import sys

def check_math():
    q = Fraction(1, 8)
    contraction = Fraction(4*63, 64**2)/(Fraction(1, 2)-q)**2
    assert contraction == Fraction(7,16) < Fraction(1, 2)
    e = Fraction(1,32)
    assert 4*e == q and 2*e + q*contraction < q
    assert 64-31 == 33 and 2*33 > 64
    print("Contraction 7/16, induction and strict-majority thresholds checked.")

def bit(word, i):
    return int(word[i]) if i < len(word) else 0

def table(e,j):
    # Representatives of the identity, complement, and nonlocal tables.
    if e == 0:
        return (j,), (0, 1)
    if e == 1:
        return (j,), (1, 0)
    if e == 2:
        return (j+1, j//2), (0, 1, 1, 0)
    return (j+5,), (0, 1)

def evaluate(word,queries,values):
    return values[sum(bit(word,a)<<i for i,a in enumerate(queries))]

def check_tree():
    nodes = {"": ""}
    records = []
    c = "01101"
    for n in range(5):
        for s in sorted(nodes):
            for t in sorted(nodes):
                if s == t:
                    continue
                for e in range(n):
                    j = len(nodes[s])
                    queries, values = table(e, j)
                    ans = evaluate(nodes[t],queries,values)
                    k = max(0, 1+max(queries)-len(nodes[t]))
                    for w in nodes:
                        z = k if w == t else (ans if w == s else 0)
                        nodes[w] += "0"*z+"1"
                    records.append((s,t,e,j))
        nodes = {s+b:word+c[n]+b for s,word in nodes.items() for b in "01"}
    for s,word in nodes.items():
        index = 0
        for n in range(5):
            for _ in range(n*(2**n)*(2**n-1)):
                index = word.index("1",index)+1
            assert word[index:index+2] == c[n]+s[n]
            index += 2
        assert index == len(word)
    for s,t,e,j in records:
        queries, values = table(e,j)
        aa = [a for u,a in nodes.items() if u.startswith(s)]
        bb = [b for v,b in nodes.items() if v.startswith(t)]
        assert all(max(queries)<len(b) for b in bb)
        assert all(bit(a,j)!=evaluate(b,queries,values) for a in aa for b in bb)
    print("Parsed 32 finite words and checked",len(records),
          "diagonal requirements after extension.")

def check_paths():
    """Finite model of the witness filter, independent of its Borel complexity."""
    from itertools import product
    # A proposed edge is described by the set of tests at which it fails.
    # The zero mask encodes a valid edge.
    universe = range(8)
    cases = 0
    for length in range(5):
        for path in product(universe, repeat=length):
            permitted = [x for x in universe if all((x & e) == 0 for e in path)]
            assert (len(permitted) == 8) == all(e == 0 for e in path)
            assert permitted == [x for x in universe
                                 if all((x & e) == 0 for e in path + (0,))]
            assert all(all((x & e) == 0 for x in permitted) for e in path)
            if any(path):
                fail = next(e for e in path if e)
                atom = fail & -fail
                assert not any(atom & x for x in permitted)
            cases += 1
    print("Checked",cases,"finite paths, including invalid prefixes and the empty path.")

def check_inclusion():
    # 0=equality, 1=middle relation, 2=top relation.
    def state(b, t, w):
        if w & b & ~t:
            return 0
        if w & t & ~b:
            return 2
        return 1
    universe = range(16)
    cases = 0
    for b in universe:
        for t in universe:
            for w in universe:
                q = state(b,t,w)
                assert state(b,b,w) == 1
                assert (q == 1) == ((w & (b ^ t)) == 0)
                assert not (b & ~t) or state(b,t,15) == 0
                for v in universe:
                    if not (t & ~v):
                        assert q <= state(b,v,w)
                        cases += 1
    print("Checked",cases,"finite monotonicity comparisons and loss precedence.")

def check_files():
    folder=Path(__file__).resolve().parent
    for row in (folder/"SHA256SUMS").read_text(encoding="ascii").splitlines():
        expected,name=row.split("  ",1)
        assert hashlib.sha256((folder/name).read_bytes()).hexdigest()==expected, name
    print("Release file digests match.")

if __name__ == "__main__":
    if not __debug__:
        sys.exit("Run without -O to enable the checks.")
    check_math()
    check_tree()
    check_paths()
    check_inclusion()
    check_files()
