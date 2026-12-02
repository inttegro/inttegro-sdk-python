from inttegro._enum_base import WireEnum

class BTAgingSpecId(WireEnum):
    """Canonical balance-transaction aging rules accepted by the payout API.

    The selected rule controls when balance transactions become eligible for
    future payouts and must be permitted by the application's operating policy.
    """
    IMMEDIATE = "bt_aging_spec_immediate"
    HOURLY_24 = "bt_aging_spec_24_hourly"
    HOURLY_48 = "bt_aging_spec_48_hourly"
    HOURLY_168 = "bt_aging_spec_168_hourly"
