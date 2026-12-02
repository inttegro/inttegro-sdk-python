from dataclasses import dataclass
from inttegro._request_base import ApiRequest
from inttegro.payout.bt_aging_spec_id import BTAgingSpecId

@dataclass(frozen=True, slots=True, kw_only=True)
class BTAgingSpecSelection(ApiRequest):
    """Select one canonical payout aging rule by its stable public ID."""
    id: BTAgingSpecId
