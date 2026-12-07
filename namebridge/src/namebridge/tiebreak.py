"""Neutral tie-break for ranked lists (week 8, 7 Dec 2026).

Ties in a score must not be broken by record identifiers: records of the same person have consecutive
identifiers in the benchmark, so ordering by identifier leaks the answer (dev: 0.682 ascending, 0.583
descending, 0.631 random for the CPIMS-style method). This key depends only on the query and the record
names, through a hash, so it is repeatable across runs and carries no information about the person.
"""
import hashlib


def neutral(query_key, record_id):
    return hashlib.sha256(f"{query_key}|{record_id}".encode("utf-8")).hexdigest()
