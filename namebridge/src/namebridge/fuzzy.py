"""Spelling-tolerant blocking (CONCEPT-IDEA §5.5; investigator's principle, 7 Dec 2026).

A name can have one or two letters more or less, a misspelling, or a 'fancy' spelling. Exact
token blocking misses those. This index finds tokens within `max_edits` letter changes using the
deletion-neighbourhood method (SymSpell): every token is indexed with its deletions of up to
`max_edits` letters; a query token's deletions are looked up, and each hit is checked with the
real edit distance. Standard library only.
"""

from collections import defaultdict


def _deletes(token, max_edits):
    out = {token}
    frontier = {token}
    for _ in range(max_edits):
        nxt = set()
        for t in frontier:
            for i in range(len(t)):
                nxt.add(t[:i] + t[i + 1:])
        out |= nxt
        frontier = nxt
    return out


def edit_distance(a, b):
    m, n = len(a), len(b)
    prev = list(range(n + 1))
    for i in range(1, m + 1):
        cur = [i] + [0] * n
        for j in range(1, n + 1):
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] != b[j - 1]))
        prev = cur
    return prev[n]


class FuzzyIndex:
    def __init__(self, tokens_by_key, max_edits=2):
        """tokens_by_key: {key: iterable of tokens}. `lookup` returns the keys."""
        self.max_edits = max_edits
        self.index = defaultdict(set)     # delete-variant -> vocabulary tokens
        self.postings = defaultdict(set)  # vocabulary token -> keys having it
        for key, toks in tokens_by_key.items():
            for t in toks:
                self.postings[t].add(key)
        for t in self.postings:
            for d in _deletes(t, max_edits):
                self.index[d].add(t)

    def similar_tokens(self, token):
        found = set()
        for d in _deletes(token, self.max_edits):
            for cand in self.index.get(d, ()):
                if edit_distance(token, cand) <= self.max_edits:
                    found.add(cand)
        return found

    def lookup(self, tokens):
        keys = set()
        for t in tokens:
            for cand in self.similar_tokens(t):
                keys |= self.postings[cand]
        return keys
