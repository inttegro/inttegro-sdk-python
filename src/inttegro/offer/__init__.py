"""Coupon, discount, and promotion response models."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any

from inttegro._model_base import ApiModel


@dataclass(frozen=True, slots=True, init=False, repr=False, eq=False)
class Coupon(ApiModel):
    id: str = field(init=False)
    code: str = field(init=False)
    profile: dict[str, Any] = field(init=False)
    reference: str | None = field(init=False)
    active: bool = field(init=False)
    benefits: list[dict[str, Any]] = field(init=False)
    promo_defaults: dict[str, Any] = field(init=False)
    custom_data: dict[str, str] = field(init=False)
    created_at: datetime = field(init=False)
    updated_at: datetime | None = field(init=False)
    archived_at: datetime | None = field(init=False)


@dataclass(frozen=True, slots=True, init=False, repr=False, eq=False)
class CouponPage(ApiModel):
    number: int = field(init=False)
    size: int = field(init=False)
    coupons: list[Coupon] = field(init=False)


@dataclass(frozen=True, slots=True, init=False, repr=False, eq=False)
class Discount(ApiModel):
    id: str = field(init=False)
    profile: dict[str, Any] = field(init=False)
    reference: str | None = field(init=False)
    conditions: list[dict[str, Any]] = field(init=False)
    applies_to: list[dict[str, Any]] = field(init=False)
    benefit: dict[str, Any] = field(init=False)
    active: bool = field(init=False)
    custom_data: dict[str, str] = field(init=False)
    created_at: datetime = field(init=False)
    updated_at: datetime | None = field(init=False)
    archived_at: datetime | None = field(init=False)


@dataclass(frozen=True, slots=True, init=False, repr=False, eq=False)
class DiscountPage(ApiModel):
    number: int = field(init=False)
    size: int = field(init=False)
    discounts: list[Discount] = field(init=False)


@dataclass(frozen=True, slots=True, init=False, repr=False, eq=False)
class Promotion(ApiModel):
    id: str = field(init=False)
    type: str = field(init=False)
    coupon: dict[str, str] | None = field(init=False)
    discount: dict[str, str] | None = field(init=False)
    profile: dict[str, Any] = field(init=False)
    schedule: dict[str, Any] = field(init=False)
    activation: dict[str, str] = field(init=False)
    priority: int = field(init=False)
    status: str = field(init=False)
    custom_data: dict[str, str] = field(init=False)
    schedule_adjustments: list[dict[str, Any]] = field(init=False)
    created_at: datetime = field(init=False)
    updated_at: datetime | None = field(init=False)
    first_activated_at: datetime | None = field(init=False)
    activated_at: datetime | None = field(init=False)
    deactivated_at: datetime | None = field(init=False)
    archived_at: datetime | None = field(init=False)


@dataclass(frozen=True, slots=True, init=False, repr=False, eq=False)
class PromotionPage(ApiModel):
    number: int = field(init=False)
    size: int = field(init=False)
    promos: list[Promotion] = field(init=False)
    coupons: list[Coupon] = field(init=False)
    discounts: list[Discount] = field(init=False)


__all__ = ["Coupon", "CouponPage", "Discount", "DiscountPage", "Promotion", "PromotionPage"]
