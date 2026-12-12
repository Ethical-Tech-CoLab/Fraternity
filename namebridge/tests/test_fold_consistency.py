"""similarity.fold must equal the shipped normalize.fold, so evaluators score what ships (audit item 5)."""

import pytest

from namebridge.normalize import fold as normalize_fold
from namebridge.similarity import fold as similarity_fold


@pytest.mark.parametrize("name", ["Jean-Baptiste", "N'Diaye", "\u014bgoy", "M\u0254s\u0254"])
def test_fold_functions_agree(name):
    assert similarity_fold(name) == normalize_fold(name)
