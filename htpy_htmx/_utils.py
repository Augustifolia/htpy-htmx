from __future__ import annotations
from collections.abc import Mapping

import htpy as h


class _HtmxAttrs(dict[str, str]):
    pass


def validate_hx_attrs(*attr_dicts: Mapping[str, h.Attribute]) -> None:
    for attr_dict in attr_dicts:
        # We know _HtmxAttrs is safe since it was constructed via our safe helpers
        if isinstance(attr_dict, _HtmxAttrs):
            continue

        for key in attr_dict.keys():
            if key.startswith("hx-on"):
                raise ValueError(
                    "hx-on attributes must be constructed via the hx.on helper from htpy-htmx"
                )
            if key.startswith("hx-vals"):
                raise ValueError(
                    "hx-cals attributes must be constructed via the hx.vals helper from htpy-htmx"
                )
            if key.startswith("hx-headers"):
                raise ValueError(
                    "hx-headers attributes must be constructed via the hx.headers helper from htpy-htmx"
                )
            if key.startswith("hx-live"):
                raise ValueError(
                    "hx-live attributes must be constructed via the ext.live helper from htpy-htmx"
                )
