"""Documents a known gap (audit 12 Dec 2026): three fold() functions disagree.

The evaluators and score.py use similarity.fold; graph_api and the generator use normalize.fold.
Until one function is chosen and the dev evaluations are re-run, the disagreement stays visible here.
"""

import pytest

from namebridge.normalize import fold as normalize_fold
from namebridge.similarity import fold as similarity_fold


@pytest.mark.xfail(reason="known gap: similarity.fold and normalize.fold differ; unify and re-run evals first", strict=True)
@pytest.mark.parametrize("name", ["Jean-Baptiste", "N'Diaye", "\u014bgoy", "M\u0254s\u0254"])
def test_fold_functions_agree(name):
    assert similarity_fold(name) == normalize_fold(name)
