"""Independent check of gp_open_certs_lt400.json: for each entry (m, k), the path visits exactly the 2m vertices
{O, I} x {0, ..., m-1} of GP(m, k_used) once each (k_used = k or m - k, the same graph; k^2 = -1 mod m, m odd), every
step is an edge, and it has the stated number s >= (2m - 1)/3 of spokes. Also checks that the table covers every pair
(m, k), 2 <= k < m/2, m odd < 400, k^2 = -1 mod m, or lists it as not certified. Standard library only."""
import json, sys
fn = sys.argv[1] if len(sys.argv) > 1 else 'gp_open_certs_lt400.json'
data = json.load(open(fn))
ok = 0
for key, d in data.items():
    m, k = map(int, key.split(','))
    ku = d['k_used']
    assert m % 2 == 1 and 2 <= k < m / 2 and (k * k + 1) % m == 0, key
    assert ku in (k, m - k), key
    P = [tuple(v) for v in d['path']]
    assert all(len(v) == 2 and v[0] in ('O', 'I') and isinstance(v[1], int) and 0 <= v[1] < m for v in P), key
    assert sorted(P) == sorted([(s, x) for s in ('O', 'I') for x in range(m)]), key   # exactly the vertex set
    for (s, x), (t, y) in zip(P, P[1:]):
        if s != t: assert x == y, key
        elif s == 'O': assert (x - y) % m in (1, m - 1), key
        else: assert (x - y) % m in (ku % m, (-ku) % m), key
    sp = sum(1 for a, b in zip(P, P[1:]) if a[0] != b[0])
    assert sp == d['spokes'] and 3 * sp >= 2 * m - 1, key
    ok += 1
pairs = [(m, k) for m in range(5, 400, 2) for k in range(2, (m + 1) // 2) if (k * k + 1) % m == 0]
missing = [f"{m},{k}" for m, k in pairs if f"{m},{k}" not in data]
print("OK", ok, "certificates;", len(pairs), "pairs in the census;", len(missing), "not certified:", " ".join(missing))
