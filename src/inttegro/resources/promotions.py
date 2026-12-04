"""Promotions resource for publishing coupons and discounts."""

from __future__ import annotations

from ..http_client import HttpClient
from .coupons import _headers


class Promotions:
    """Manage the publication and lifecycle of promotions.

    Access this service as ``InttegroClient.promotions``.
    """

    def __init__(self, http: HttpClient):
        self.http = http

    def create(self, payload: dict, idempotency_key: str | None = None):
        """Create a promotion through ``POST /promos/create``."""
        return self.http.post_with_headers(
            "/promos/create", payload, _headers(idempotency_key)
        )

    def lookup(self, promo_id: str):
        """Look up a promotion through ``POST /promos/lookup``."""
        return self.http.post("/promos/lookup", {"promo_id": promo_id})

    def update(self, payload: dict, idempotency_key: str | None = None):
        """Update a promotion through ``POST /promos/update``."""
        return self.http.post_with_headers(
            "/promos/update", payload, _headers(idempotency_key)
        )

    def page(self, payload: dict):
        """Page through promotions with ``POST /promos/page``."""
        return self.http.post("/promos/page", payload)

    def activate(self, promo_id: str, idempotency_key: str | None = None):
        """Activate a promotion through ``POST /promos/activate``."""
        return self._action("/promos/activate", promo_id, idempotency_key)

    def deactivate(self, promo_id: str, idempotency_key: str | None = None):
        """Deactivate a promotion through ``POST /promos/deactivate``."""
        return self._action("/promos/deactivate", promo_id, idempotency_key)

    def adjust_schedule(self, payload: dict, idempotency_key: str | None = None):
        """Adjust a promotion schedule through ``POST /promos/adjust_schedule``."""
        return self.http.post_with_headers(
            "/promos/adjust_schedule", payload, _headers(idempotency_key)
        )

    def archive(self, promo_id: str, idempotency_key: str | None = None):
        """Archive a promotion through ``POST /promos/archive``."""
        return self._action("/promos/archive", promo_id, idempotency_key)

    def _action(self, path: str, promo_id: str, key: str | None):
        return self.http.post_with_headers(
            path, {"promo_id": promo_id}, _headers(key)
        )
