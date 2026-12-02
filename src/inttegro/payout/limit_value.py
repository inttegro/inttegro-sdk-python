from __future__ import annotations
from dataclasses import dataclass, field
from inttegro._model_base import ApiModel

@dataclass(frozen=True, slots=True, init=False, repr=False, eq=False)
class LimitValue(ApiModel):
    """A payout limit expressed in the currency's smallest unit."""
    value: int = field(init=False)
