"""Band construction (Fable's, generalised): GP(m,k), d = gcd(k+1, m) >= 2 (else use -k).
Rows = index mod d; outer +1 raises the row, inner +k lowers it (k = -1 mod d).
Square band rows {i,i+1}: cycle O_x,O_{x+1},I_{x+1},I_{x+1+k},O_{x+1+k},...  (period 1+k, m/d periods).
Hexagon band rows {i,i+1,i+2} (d odd): O_x,O_{x+1},O_{x+2},I_{x+2},I_{x+2+k},I_{x+2+2k},O_{x+2+2k},...
Chain: enter band at O_x (row i), go round the band away from O_{x+1}, end at O_{x+1}, hop to O_{x+2}.
Verify: Hamiltonian path of GP(m,k), rung count = m (d even) or (d-1)m/d (d odd), >= (2m-1)/3.
usage: gp_band.py MMAX"""
import sys
from math import gcd

def band_cycle(m, k, x, rows):
    """cycle as list starting at O_x, with O_{x+1} as its second vertex"""
    cyc = []; y = x
    c = rows * (1)  # outer steps per period = rows-1, inner steps = rows-1
    while True:
        for t in range(rows): cyc.append(('O', (y + t) % m))
        z = (y + rows - 1) % m
        for t in range(rows): cyc.append(('I', (z + t * k) % m))
        y = (z + (rows - 1) * k) % m
        if y == x % m: break
    return cyc

def build(m, k):
    d = gcd(k + 1, m)
    if d < 2: return None
    bands = []
    i = 0
    if d % 2 == 0:
        bands = [2] * (d // 2)
    else:
        bands = [2] * ((d - 3) // 2) + [3]
    path = []; x = 0
    for b in bands:
        cyc = band_cycle(m, k, x, b)
        assert cyc[1] == ('O', (x + 1) % m)
        # go from O_x the long way: O_x, cyc[-1], cyc[-2], ..., cyc[1] = O_{x+1}
        seg = [cyc[0]] + cyc[:0:-1]
        path += seg
        x = (x + b) % m   # next band entry O_{x+b}: hop from O_{x+b-1}? check below
    return path, d, bands

def check(m, k, path):
    adj = lambda u, v: (u[0] == v[0] == 'O' and (u[1] - v[1]) % m in (1, m - 1)) or \
                       (u[0] == v[0] == 'I' and (u[1] - v[1]) % m in (k % m, (-k) % m)) or \
                       (u[0] != v[0] and u[1] == v[1])
    assert len(path) == 2 * m and len(set(path)) == 2 * m, "not spanning/distinct"
    for u, v in zip(path, path[1:]): assert adj(u, v), (u, v)
    return sum(1 for u, v in zip(path, path[1:]) if u[0] != v[0])

M = int(sys.argv[1]); cnt = 0
for m in range(3, M):
    for k in range(1, m):
        if gcd(k, m) != 1: continue
        kk = k
        if gcd(k + 1, m) < 2: kk = m - k
        if gcd(kk + 1, m) < 2: continue
        sq = (k * k) % m
        if sq not in (1, m - 1): continue
        path, d, bands = build(m, kk)
        r = check(m, kk, path)
        exp = m if d % 2 == 0 else (d - 1) * m // d
        assert r == exp, (m, k, r, exp)
        assert 3 * r >= 2 * m - 1
        cnt += 1
print("OK", cnt, "pairs (m,k) with k^2 = +-1 and gcd(k+-1,m) >= 2, m <", M)
