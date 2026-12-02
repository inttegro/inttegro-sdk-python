"""Models, requests, and enums for the Inttegro payout resource.

The primary returned object is ``inttegro.payout.Payout``. Related request types, nested response shapes, and string-backed enums are exported from this singular namespace. Public members load lazily, so importing one resource does not eagerly import the entire SDK."""

from importlib import import_module
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from .amount_limits import AmountLimits as AmountLimits
    from .amount_limits_by_currency import AmountLimitsByCurrency as AmountLimitsByCurrency
    from .amount_limits_input import AmountLimitsInput as AmountLimitsInput
    from .amount_range_input import AmountRangeInput as AmountRangeInput
    from .bt_aging_spec_id import BTAgingSpecId as BTAgingSpecId
    from .bt_aging_spec_selection import BTAgingSpecSelection as BTAgingSpecSelection
    from .balance_transaction import BalanceTransaction as BalanceTransaction
    from .balance_transaction_status import BalanceTransactionStatus as BalanceTransactionStatus
    from .cancel_request import CancelRequest as CancelRequest
    from .cancel_response import CancelResponse as CancelResponse
    from .disable_automatic_request import DisableAutomaticRequest as DisableAutomaticRequest
    from .disable_automatic_response import DisableAutomaticResponse as DisableAutomaticResponse
    from .destinations import Destinations as Destinations
    from .destinations_input import DestinationsInput as DestinationsInput
    from .enable_automatic_request import EnableAutomaticRequest as EnableAutomaticRequest
    from .enable_automatic_response import EnableAutomaticResponse as EnableAutomaticResponse
    from .error import Error as Error
    from .failure import Failure as Failure
    from .failure_reason import FailureReason as FailureReason
    from .get_settings_request import GetSettingsRequest as GetSettingsRequest
    from .get_settings_response import GetSettingsResponse as GetSettingsResponse
    from .lookup_request import LookupRequest as LookupRequest
    from .lookup_response import LookupResponse as LookupResponse
    from .page import Page as Page
    from .page_request import PageRequest as PageRequest
    from .page_response import PageResponse as PageResponse
    from .payout import Payout as Payout
    from .limit_value import LimitValue as LimitValue
    from .limits_input import LimitsInput as LimitsInput
    from .set_bt_aging_spec_request import SetBTAgingSpecRequest as SetBTAgingSpecRequest
    from .set_destinations_request import SetDestinationsRequest as SetDestinationsRequest
    from .set_destinations_response import SetDestinationsResponse as SetDestinationsResponse
    from .set_limits_request import SetLimitsRequest as SetLimitsRequest
    from .settings_lookup import SettingsLookup as SettingsLookup
    from .settings_lookup_schedule import SettingsLookupSchedule as SettingsLookupSchedule
    from .settings_lookup_schedule_aging_spec import SettingsLookupScheduleAgingSpec as SettingsLookupScheduleAgingSpec
    from .settings_limits import SettingsLimits as SettingsLimits
    from .settings_mutation import SettingsMutation as SettingsMutation
    from .settings_mutation_schedule import SettingsMutationSchedule as SettingsMutationSchedule
    from .settings_mutation_schedule_spec import SettingsMutationScheduleSpec as SettingsMutationScheduleSpec
    from .status import Status as Status


_EXPORTS: dict[str, tuple[str, str]] = {
    "AmountLimits": ("inttegro.payout.amount_limits", "AmountLimits"),
    "AmountLimitsByCurrency": ("inttegro.payout.amount_limits_by_currency", "AmountLimitsByCurrency"),
    "AmountLimitsInput": ("inttegro.payout.amount_limits_input", "AmountLimitsInput"),
    "AmountRangeInput": ("inttegro.payout.amount_range_input", "AmountRangeInput"),
    "BTAgingSpecId": ("inttegro.payout.bt_aging_spec_id", "BTAgingSpecId"),
    "BTAgingSpecSelection": ("inttegro.payout.bt_aging_spec_selection", "BTAgingSpecSelection"),
    "BalanceTransaction": ("inttegro.payout.balance_transaction", "BalanceTransaction"),
    "BalanceTransactionStatus": ("inttegro.payout.balance_transaction_status", "BalanceTransactionStatus"),
    "CancelRequest": ("inttegro.payout.cancel_request", "CancelRequest"),
    "CancelResponse": ("inttegro.payout.cancel_response", "CancelResponse"),
    "DisableAutomaticRequest": ("inttegro.payout.disable_automatic_request", "DisableAutomaticRequest"),
    "DisableAutomaticResponse": ("inttegro.payout.disable_automatic_response", "DisableAutomaticResponse"),
    "Destinations": ("inttegro.payout.destinations", "Destinations"),
    "DestinationsInput": ("inttegro.payout.destinations_input", "DestinationsInput"),
    "EnableAutomaticRequest": ("inttegro.payout.enable_automatic_request", "EnableAutomaticRequest"),
    "EnableAutomaticResponse": ("inttegro.payout.enable_automatic_response", "EnableAutomaticResponse"),
    "Error": ("inttegro.payout.error", "Error"),
    "Failure": ("inttegro.payout.failure", "Failure"),
    "FailureReason": ("inttegro.payout.failure_reason", "FailureReason"),
    "GetSettingsRequest": ("inttegro.payout.get_settings_request", "GetSettingsRequest"),
    "GetSettingsResponse": ("inttegro.payout.get_settings_response", "GetSettingsResponse"),
    "LookupRequest": ("inttegro.payout.lookup_request", "LookupRequest"),
    "LookupResponse": ("inttegro.payout.lookup_response", "LookupResponse"),
    "Page": ("inttegro.payout.page", "Page"),
    "PageRequest": ("inttegro.payout.page_request", "PageRequest"),
    "PageResponse": ("inttegro.payout.page_response", "PageResponse"),
    "Payout": ("inttegro.payout.payout", "Payout"),
    "LimitValue": ("inttegro.payout.limit_value", "LimitValue"),
    "LimitsInput": ("inttegro.payout.limits_input", "LimitsInput"),
    "SetBTAgingSpecRequest": ("inttegro.payout.set_bt_aging_spec_request", "SetBTAgingSpecRequest"),
    "SetDestinationsRequest": ("inttegro.payout.set_destinations_request", "SetDestinationsRequest"),
    "SetDestinationsResponse": ("inttegro.payout.set_destinations_response", "SetDestinationsResponse"),
    "SetLimitsRequest": ("inttegro.payout.set_limits_request", "SetLimitsRequest"),
    "SettingsLookup": ("inttegro.payout.settings_lookup", "SettingsLookup"),
    "SettingsLookupSchedule": ("inttegro.payout.settings_lookup_schedule", "SettingsLookupSchedule"),
    "SettingsLookupScheduleAgingSpec": ("inttegro.payout.settings_lookup_schedule_aging_spec", "SettingsLookupScheduleAgingSpec"),
    "SettingsLimits": ("inttegro.payout.settings_limits", "SettingsLimits"),
    "SettingsMutation": ("inttegro.payout.settings_mutation", "SettingsMutation"),
    "SettingsMutationSchedule": ("inttegro.payout.settings_mutation_schedule", "SettingsMutationSchedule"),
    "SettingsMutationScheduleSpec": ("inttegro.payout.settings_mutation_schedule_spec", "SettingsMutationScheduleSpec"),
    "Status": ("inttegro.payout.status", "Status"),
}

__all__ = [
    "AmountLimits",
    "AmountLimitsByCurrency",
    "AmountLimitsInput",
    "AmountRangeInput",
    "BTAgingSpecId",
    "BTAgingSpecSelection",
    "BalanceTransaction",
    "BalanceTransactionStatus",
    "CancelRequest",
    "CancelResponse",
    "DisableAutomaticRequest",
    "DisableAutomaticResponse",
    "Destinations",
    "DestinationsInput",
    "EnableAutomaticRequest",
    "EnableAutomaticResponse",
    "Error",
    "Failure",
    "FailureReason",
    "GetSettingsRequest",
    "GetSettingsResponse",
    "LookupRequest",
    "LookupResponse",
    "Page",
    "PageRequest",
    "PageResponse",
    "Payout",
    "LimitValue",
    "LimitsInput",
    "SetBTAgingSpecRequest",
    "SetDestinationsRequest",
    "SetDestinationsResponse",
    "SetLimitsRequest",
    "SettingsLookup",
    "SettingsLookupSchedule",
    "SettingsLookupScheduleAgingSpec",
    "SettingsLimits",
    "SettingsMutation",
    "SettingsMutationSchedule",
    "SettingsMutationScheduleSpec",
    "Status",
]


def __getattr__(name: str) -> Any:
    """Load a public resource type on first access."""
    try:
        module_name, attribute_name = _EXPORTS[name]
    except KeyError:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}") from None
    value = getattr(import_module(module_name), attribute_name)
    globals()[name] = value
    return value
