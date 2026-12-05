"""Amount in the ``inttegro.balance_transaction`` resource namespace.

Generated from the Inttegro API contract; do not edit by hand.
"""

from __future__ import annotations
from dataclasses import dataclass, field
from inttegro._model_base import ApiModel


@dataclass(frozen=True, slots=True, init=False, repr=False, eq=False)
class Amount(ApiModel):
    """Typed amount data in the balance transaction resource namespace.

    Instances are immutable API responses. ``from_dict()`` decodes nested
    objects, string-backed enums, and timezone-aware ISO-8601 timestamps;
    ``to_dict()`` returns the corresponding JSON-compatible wire shape.
    Fields not returned by the API remain absent and can still be queried
    through mapping-style access.

    API contract schema: ``BalanceTransactionAmount``.
    """
    available: int | None = field(init=False)
    """Payment-only available partition in minor units. Optional. Python type: ``int | None``; wire name: ``available``; JSON type: integer or absent"""
    currency: str = field(init=False)
    """Currency code as stored on the transaction. Required. Python type: ``str``; wire name: ``currency``; JSON type: string"""
    pending: int | None = field(init=False)
    """Payment-only pending partition in minor units. Optional. Python type: ``int | None``; wire name: ``pending``; JSON type: integer or absent"""
    spent: int | None = field(init=False)
    """Payment-only spent partition in minor units; zero remains present. Optional. Python type: ``int | None``; wire name: ``spent``; JSON type: integer or absent"""
    value: int = field(init=False)
    """Unsigned amount in the currency's smallest unit. Required. Python type: ``int``; wire name: ``value``; JSON type: integer. Constraints: minimum 0"""
