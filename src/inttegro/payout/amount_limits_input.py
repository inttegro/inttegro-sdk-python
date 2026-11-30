from dataclasses import dataclass
from inttegro._request_base import ApiRequest
from inttegro.payout.amount_range_input import AmountRangeInput

@dataclass(frozen=True, slots=True, kw_only=True)
class AmountLimitsInput(ApiRequest):
    """Closed currency-specific payout-limit input."""
    ghs: AmountRangeInput
