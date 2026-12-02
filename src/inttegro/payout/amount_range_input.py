from dataclasses import dataclass
from inttegro._request_base import ApiRequest

@dataclass(frozen=True, slots=True, kw_only=True)
class AmountRangeInput(ApiRequest):
    """Inclusive GHS payout range expressed in pesewas.

    ``min`` is the smallest permitted payout and must not exceed ``max``.
    """
    min: int
    max: int
