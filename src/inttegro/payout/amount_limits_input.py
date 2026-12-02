from dataclasses import dataclass
from inttegro._request_base import ApiRequest
from inttegro.payout.amount_range_input import AmountRangeInput

@dataclass(frozen=True, slots=True, kw_only=True)
class AmountLimitsInput(ApiRequest):
    """Currency-specific ranges accepted by the payout limits operation.

    The current public request shape accepts only the ``ghs`` range.
    """
    ghs: AmountRangeInput
