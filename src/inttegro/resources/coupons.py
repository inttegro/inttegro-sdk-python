"""Coupons resource for defining reusable customer incentives."""

from __future__ import annotations

from ..http_client import HttpClient


class Coupons:
    """Create, inspect, update, page, and archive coupon definitions.

    Access this service as ``InttegroClient.coupons``.
    """

    def __init__(self, http: HttpClient):
        self.http = http

    def create(self, payload: dict, idempotency_key: str | None = None):
        """Create a coupon through ``POST /coupons/create``."""
        return self.http.post_with_headers(
            "/coupons/create", payload, _headers(idempotency_key)
        )

    def lookup(self, coupon_id: str):
        """Look up a coupon through ``POST /coupons/lookup``."""
        return self.http.post("/coupons/lookup", {"coupon_id": coupon_id})

    def update(self, payload: dict, idempotency_key: str | None = None):
        """Update a coupon through ``POST /coupons/update``."""
        return self.http.post_with_headers(
            "/coupons/update", payload, _headers(idempotency_key)
        )

    def page(self, payload: dict):
        """Page through coupons with ``POST /coupons/page``."""
        return self.http.post("/coupons/page", payload)

    def archive(self, coupon_id: str, idempotency_key: str | None = None):
        """Archive a coupon through ``POST /coupons/archive``."""
        return self.http.post_with_headers(
            "/coupons/archive",
            {"coupon_id": coupon_id},
            _headers(idempotency_key),
        )


def _headers(key: str | None) -> dict[str, str]:
    return {"Idempotency-Key": key} if key else {}
