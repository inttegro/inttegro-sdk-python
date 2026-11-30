from inttegro._enum_base import WireEnum

class BTAgingSpecId(WireEnum):
    """Supported balance-transaction aging rules for payouts."""
    IMMEDIATE = "bt_aging_spec_immediate"
    HOURLY_24 = "bt_aging_spec_24_hourly"
    HOURLY_48 = "bt_aging_spec_48_hourly"
    HOURLY_168 = "bt_aging_spec_168_hourly"
