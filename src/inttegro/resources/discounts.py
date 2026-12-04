"""Discounts resource for defining automatic order incentives."""

from __future__ import annotations

from ..http_client import HttpClient
from .coupons import _headers


class Discounts:
    """Create, inspect, update, page, and archive discount definitions.

    Access this service as ``InttegroClient.discounts``.
    """

    def __init__(self, http: HttpClient):
        self.http = http

    def create(self, payload: dict, idempotency_key: str | None = None):
        """Create a discount through ``POST /discounts/create``."""
        return self.http.post_with_headers(
            "/discounts/create", payload, _headers(idempotency_key)
        )

    def lookup(self, discount_id: str):
        """Look up a discount through ``POST /discounts/lookup``."""
        return self.http.post("/discounts/lookup", {"discount_id": discount_id})

    def update(self, payload: dict, idempotency_key: str | None = None):
        """Update a discount through ``POST /discounts/update``."""
        return self.http.post_with_headers(
            "/discounts/update", payload, _headers(idempotency_key)
        )

    def page(self, payload: dict):
        """Page through discounts with ``POST /discounts/page``."""
        return self.http.post("/discounts/page", payload)

    def archive(self, discount_id: str, idempotency_key: str | None = None):
        """Archive a discount through ``POST /discounts/archive``."""
        return self.http.post_with_headers(
            "/discounts/archive",
            {"discount_id": discount_id},
            _headers(idempotency_key),
        )
