from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.subscription_pricing_source_price import (
        SubscriptionPricingSourcePrice,
    )


T = TypeVar("T", bound="SubscriptionPricingSourcePlan")


@_attrs_define
class SubscriptionPricingSourcePlan:
    """Subscription billing plan.

    Attributes:
        billing_interval (str | Unset):
        billing_interval_count (int | Unset):
        code (str | Unset):
        is_current_plan (bool | Unset):
        name (str | Unset):
        prices (list[SubscriptionPricingSourcePrice] | Unset):
        upgrades_to (Any | None | Unset):
    """

    billing_interval: str | Unset = UNSET
    billing_interval_count: int | Unset = UNSET
    code: str | Unset = UNSET
    is_current_plan: bool | Unset = UNSET
    name: str | Unset = UNSET
    prices: list[SubscriptionPricingSourcePrice] | Unset = UNSET
    upgrades_to: Any | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        billing_interval = self.billing_interval

        billing_interval_count = self.billing_interval_count

        code = self.code

        is_current_plan = self.is_current_plan

        name = self.name

        prices: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.prices, Unset):
            prices = []
            for prices_item_data in self.prices:
                prices_item = prices_item_data.to_dict()
                prices.append(prices_item)

        upgrades_to: Any | None | Unset
        if isinstance(self.upgrades_to, Unset):
            upgrades_to = UNSET
        else:
            upgrades_to = self.upgrades_to

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if billing_interval is not UNSET:
            field_dict["billing_interval"] = billing_interval
        if billing_interval_count is not UNSET:
            field_dict["billing_interval_count"] = billing_interval_count
        if code is not UNSET:
            field_dict["code"] = code
        if is_current_plan is not UNSET:
            field_dict["is_current_plan"] = is_current_plan
        if name is not UNSET:
            field_dict["name"] = name
        if prices is not UNSET:
            field_dict["prices"] = prices
        if upgrades_to is not UNSET:
            field_dict["upgrades_to"] = upgrades_to

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.subscription_pricing_source_price import (
            SubscriptionPricingSourcePrice,
        )

        d = dict(src_dict)
        billing_interval = d.pop("billing_interval", UNSET)

        billing_interval_count = d.pop("billing_interval_count", UNSET)

        code = d.pop("code", UNSET)

        is_current_plan = d.pop("is_current_plan", UNSET)

        name = d.pop("name", UNSET)

        _prices = d.pop("prices", UNSET)
        prices: list[SubscriptionPricingSourcePrice] | Unset = UNSET
        if _prices is not UNSET:
            prices = []
            for prices_item_data in _prices:
                prices_item = SubscriptionPricingSourcePrice.from_dict(prices_item_data)

                prices.append(prices_item)

        def _parse_upgrades_to(data: object) -> Any | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Any | None | Unset, data)

        upgrades_to = _parse_upgrades_to(d.pop("upgrades_to", UNSET))

        subscription_pricing_source_plan = cls(
            billing_interval=billing_interval,
            billing_interval_count=billing_interval_count,
            code=code,
            is_current_plan=is_current_plan,
            name=name,
            prices=prices,
            upgrades_to=upgrades_to,
        )

        subscription_pricing_source_plan.additional_properties = d
        return subscription_pricing_source_plan

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
