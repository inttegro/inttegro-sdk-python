"""AmountLimits in the ``inttegro.payout`` resource namespace.

Generated from the Inttegro API contract; do not edit by hand.
"""

from __future__ import annotations
from dataclasses import dataclass, field
from inttegro._model_base import ApiModel
from inttegro.payout.limit_value import LimitValue


@dataclass(frozen=True, slots=True, init=False, repr=False, eq=False)
class AmountLimits(ApiModel):
    """Inclusive payout amount range."""

    min: LimitValue = field(init=False)
    """Smallest permitted payout amount. Required. Python type: ``LimitValue``; wire name: ``min``; JSON type: object"""
    max: LimitValue = field(init=False)
    """Largest permitted payout amount. Required. Python type: ``LimitValue``; wire name: ``max``; JSON type: object"""
