from __future__ import annotations
from dataclasses import dataclass, field
from inttegro._model_base import ApiModel
from inttegro.payout.amount_limits import AmountLimits

@dataclass(frozen=True, slots=True, init=False, repr=False, eq=False)
class AmountLimitsByCurrency(ApiModel):
    """Closed set of currency-specific payout limits returned by the API."""
    ghs: AmountLimits = field(init=False)
