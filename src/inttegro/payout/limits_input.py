from dataclasses import dataclass
from inttegro._request_base import ApiRequest
from inttegro.payout.amount_limits_input import AmountLimitsInput

@dataclass(frozen=True, slots=True, kw_only=True)
class LimitsInput(ApiRequest):
    """Typed payout limits to update.

    ``amount`` contains inclusive ranges keyed by supported currency.
    """
    amount: AmountLimitsInput
