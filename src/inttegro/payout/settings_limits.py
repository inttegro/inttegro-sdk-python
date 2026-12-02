"""SettingsLimits in the ``inttegro.payout`` resource namespace.

Generated from the Inttegro API contract; do not edit by hand.
"""

from __future__ import annotations
from dataclasses import dataclass, field
from inttegro._model_base import ApiModel


@dataclass(frozen=True, slots=True, init=False, repr=False, eq=False)
class SettingsLimits(ApiModel):
    """Platform limits applied to payouts."""

    amount: AmountLimitsByCurrency = field(init=False)
    """Closed currency-specific payout ranges. Required. Python type: ``AmountLimitsByCurrency``; wire name: ``amount``; JSON type: object"""


from inttegro.payout.amount_limits_by_currency import AmountLimitsByCurrency
