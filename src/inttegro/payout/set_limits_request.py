from dataclasses import dataclass
from inttegro._request_base import ApiRequest
from inttegro.payout.limits_input import LimitsInput

@dataclass(frozen=True, slots=True, kw_only=True)
class SetLimitsRequest(ApiRequest):
    """Request for updating the application's payout amount limits."""
    limits: LimitsInput
