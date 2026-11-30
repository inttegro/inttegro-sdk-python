from dataclasses import dataclass
from inttegro._request_base import ApiRequest

@dataclass(frozen=True, slots=True, kw_only=True)
class AmountRangeInput(ApiRequest):
    """Inclusive GHS payout range expressed in pesewas."""
    min: int
    max: int
