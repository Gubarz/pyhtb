from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.subscription_pricing_source_plan import SubscriptionPricingSourcePlan
    from ..models.subscription_pricing_source_product_entitlements import (
        SubscriptionPricingSourceProductEntitlements,
    )


T = TypeVar("T", bound="SubscriptionPricingSourceProduct")


@_attrs_define
class SubscriptionPricingSourceProduct:
    """Subscription product and available plans.

    Attributes:
        entitlements (SubscriptionPricingSourceProductEntitlements | Unset):
        perks (str | Unset):
        plans (list[SubscriptionPricingSourcePlan] | Unset):
        type_ (str | Unset):
        upgrades_to (list[str] | Unset):
    """

    entitlements: SubscriptionPricingSourceProductEntitlements | Unset = UNSET
    perks: str | Unset = UNSET
    plans: list[SubscriptionPricingSourcePlan] | Unset = UNSET
    type_: str | Unset = UNSET
    upgrades_to: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        entitlements: dict[str, Any] | Unset = UNSET
        if not isinstance(self.entitlements, Unset):
            entitlements = self.entitlements.to_dict()

        perks = self.perks

        plans: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.plans, Unset):
            plans = []
            for plans_item_data in self.plans:
                plans_item = plans_item_data.to_dict()
                plans.append(plans_item)

        type_ = self.type_

        upgrades_to: list[str] | Unset = UNSET
        if not isinstance(self.upgrades_to, Unset):
            upgrades_to = self.upgrades_to

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if entitlements is not UNSET:
            field_dict["entitlements"] = entitlements
        if perks is not UNSET:
            field_dict["perks"] = perks
        if plans is not UNSET:
            field_dict["plans"] = plans
        if type_ is not UNSET:
            field_dict["type"] = type_
        if upgrades_to is not UNSET:
            field_dict["upgrades_to"] = upgrades_to

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.subscription_pricing_source_plan import (
            SubscriptionPricingSourcePlan,
        )
        from ..models.subscription_pricing_source_product_entitlements import (
            SubscriptionPricingSourceProductEntitlements,
        )

        d = dict(src_dict)
        _entitlements = d.pop("entitlements", UNSET)
        entitlements: SubscriptionPricingSourceProductEntitlements | Unset
        if isinstance(_entitlements, Unset):
            entitlements = UNSET
        else:
            entitlements = SubscriptionPricingSourceProductEntitlements.from_dict(
                _entitlements
            )

        perks = d.pop("perks", UNSET)

        _plans = d.pop("plans", UNSET)
        plans: list[SubscriptionPricingSourcePlan] | Unset = UNSET
        if _plans is not UNSET:
            plans = []
            for plans_item_data in _plans:
                plans_item = SubscriptionPricingSourcePlan.from_dict(plans_item_data)

                plans.append(plans_item)

        type_ = d.pop("type", UNSET)

        upgrades_to = cast(list[str], d.pop("upgrades_to", UNSET))

        subscription_pricing_source_product = cls(
            entitlements=entitlements,
            perks=perks,
            plans=plans,
            type_=type_,
            upgrades_to=upgrades_to,
        )

        subscription_pricing_source_product.additional_properties = d
        return subscription_pricing_source_product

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
