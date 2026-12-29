from typing import Any

import pytest
import htpy as h
from htpy_htmx import hx, ext


@pytest.fixture(autouse=True)
def add_htpy_htmx(doctest_namespace: Any) -> None:
    h.Element.__repr__ = h.Element.__str__  # type: ignore[method-assign]
    doctest_namespace["h"] = h
    doctest_namespace["hx"] = hx
    doctest_namespace["ext"] = ext
