from dataclasses import dataclass, field
from inttegro._request_base import ApiRequest
from inttegro.payout.bt_aging_spec_selection import BTAgingSpecSelection

@dataclass(frozen=True, slots=True, kw_only=True)
class SetBTAgingSpecRequest(ApiRequest):
    """Request for changing payout balance-transaction aging."""
    bt_aging_spec: BTAgingSpecSelection = field(metadata={"wire_name": "bt_aging_spec"})
