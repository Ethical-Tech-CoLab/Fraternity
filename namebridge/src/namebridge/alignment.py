"""Alignment-based name score with operation weights learned from labelled pairs (week 8, 7 Dec 2026).

Each name is aligned with the record's name by edit operations (match, substitution, insertion, deletion).
The log-odds of each operation are learned from the TRAIN split only: how often it appears in same-person pairs
versus random pairs. The score is the best alignment, plus the sex evidence from score.py. Synthetic data only.
"""
import sys, math, random
sys.path.insert(0, "src")
from collections import defaultdict, Counter
from pathlib import Path
from namebridge.similarity import fold
GAP = "-"

def ops_of(a, b):
    """Levenshtein alignment ops between two strings (match/sub as pairs; gaps as (c,'-') or ('-',c))."""
    n, m = len(a), len(b)
    D = [[0]*(m+1) for _ in range(n+1)]
    for i in range(1, n+1): D[i][0] = i
    for j in range(1, m+1): D[0][j] = j
    for i in range(1, n+1):
        for j in range(1, m+1):
            D[i][j] = min(D[i-1][j]+1, D[i][j-1]+1, D[i-1][j-1] + (0 if a[i-1]==b[j-1] else 1))
    i, j, out = n, m, []
    while i > 0 or j > 0:
        if i > 0 and j > 0 and D[i][j] == D[i-1][j-1] + (0 if a[i-1]==b[j-1] else 1):
            out.append((a[i-1], b[j-1])); i -= 1; j -= 1
        elif i > 0 and D[i][j] == D[i-1][j] + 1:
            out.append((a[i-1], GAP)); i -= 1
        else:
            out.append((GAP, b[j-1])); j -= 1
    return out

def learn(train, rng, pairs=30000):
    by = defaultdict(list)
    for r in train: by[r["person"]].append(fold(r["name"]))
    same = []
    for names in by.values():
        for a, b in zip(names, names[1:]): same.append((a, b))
    rng.shuffle(same); same = same[:pairs]
    recs = [fold(r["name"]) for r in train]
    rand = []
    for _ in range(pairs):
        a, b = rng.choice(recs), rng.choice(recs)
        if a != b: rand.append((a, b))
    S, R = Counter(), Counter()
    for a, b in same:
        S.update(ops_of(a, b))
    for a, b in rand:
        R.update(ops_of(a, b))
    nS, nR = sum(S.values()), sum(R.values())
    K = 60  # smoothing over the alphabet of pairs
    keys = set(S) | set(R)
    w = {}
    for k in keys:
        w[k] = math.log((S[k]+1)/(nS+K)) - math.log((R[k]+1)/(nR+K))
    default = math.log(1/(nS+K)) - math.log(1/(nR+K))
    return w, default

def align_score(a, b, w, default):
    """Max over alignments of the summed learned log-odds (higher = more alike)."""
    n, m = len(a), len(b)
    NEG = -1e18
    D = [[NEG]*(m+1) for _ in range(n+1)]
    D[0][0] = 0.0
    g = lambda k: w.get(k, default)
    for i in range(1, n+1): D[i][0] = D[i-1][0] + g((a[i-1], GAP))
    for j in range(1, m+1): D[0][j] = D[0][j-1] + g((GAP, b[j-1]))
    for i in range(1, n+1):
        ai = a[i-1]
        for j in range(1, m+1):
            bj = b[j-1]
            D[i][j] = max(D[i-1][j-1] + g((ai, bj)), D[i-1][j] + g((ai, GAP)), D[i][j-1] + g((GAP, bj)))
    return D[n][m]
