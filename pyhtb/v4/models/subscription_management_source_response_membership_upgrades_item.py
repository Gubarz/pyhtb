from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.subscription_management_source_response_membership_upgrades_item_entitlements import (
        SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlements,
    )
    from ..models.subscription_management_source_response_membership_upgrades_item_pricing_type_0 import (
        SubscriptionManagementSourceResponseMembershipUpgradesItemPricingType0,
    )


T = TypeVar("T", bound="SubscriptionManagementSourceResponseMembershipUpgradesItem")


@_attrs_define
class SubscriptionManagementSourceResponseMembershipUpgradesItem:
    """
    Attributes:
        entitlements (SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlements | Unset):
        name (str | Unset):
        pricing (None | SubscriptionManagementSourceResponseMembershipUpgradesItemPricingType0 | Unset):
        recurly_plan (str | Unset):
        type_ (str | Unset):
    """

    entitlements: (
        SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlements | Unset
    ) = UNSET
    name: str | Unset = UNSET
    pricing: (
        None
        | SubscriptionManagementSourceResponseMembershipUpgradesItemPricingType0
        | Unset
    ) = UNSET
    recurly_plan: str | Unset = UNSET
    type_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.subscription_management_source_response_membership_upgrades_item_pricing_type_0 import (
            SubscriptionManagementSourceResponseMembershipUpgradesItemPricingType0,
        )

        entitlements: dict[str, Any] | Unset = UNSET
        if not isinstance(self.entitlements, Unset):
            entitlements = self.entitlements.to_dict()

        name = self.name

        pricing: dict[str, Any] | None | Unset
        if isinstance(self.pricing, Unset):
            pricing = UNSET
        elif isinstance(
            self.pricing,
            SubscriptionManagementSourceResponseMembershipUpgradesItemPricingType0,
        ):
            pricing = self.pricing.to_dict()
        else:
            pricing = self.pricing

        recurly_plan = self.recurly_plan

        type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if entitlements is not UNSET:
            field_dict["entitlements"] = entitlements
        if name is not UNSET:
            field_dict["name"] = name
        if pricing is not UNSET:
            field_dict["pricing"] = pricing
        if recurly_plan is not UNSET:
            field_dict["recurlyPlan"] = recurly_plan
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.subscription_management_source_response_membership_upgrades_item_entitlements import (
            SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlements,
        )
        from ..models.subscription_management_source_response_membership_upgrades_item_pricing_type_0 import (
            SubscriptionManagementSourceResponseMembershipUpgradesItemPricingType0,
        )

        d = dict(src_dict)
        _entitlements = d.pop("entitlements", UNSET)
        entitlements: (
            SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlements
            | Unset
        )
        if isinstance(_entitlements, Unset):
            entitlements = UNSET
        else:
            entitlements = SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlements.from_dict(
                _entitlements
            )

        name = d.pop("name", UNSET)

        def _parse_pricing(
            data: object,
        ) -> (
            None
            | SubscriptionManagementSourceResponseMembershipUpgradesItemPricingType0
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pricing_type_0 = SubscriptionManagementSourceResponseMembershipUpgradesItemPricingType0.from_dict(
                    data
                )

                return pricing_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | SubscriptionManagementSourceResponseMembershipUpgradesItemPricingType0
                | Unset,
                data,
            )

        pricing = _parse_pricing(d.pop("pricing", UNSET))

        recurly_plan = d.pop("recurlyPlan", UNSET)

        type_ = d.pop("type", UNSET)

        subscription_management_source_response_membership_upgrades_item = cls(
            entitlements=entitlements,
            name=name,
            pricing=pricing,
            recurly_plan=recurly_plan,
            type_=type_,
        )

        subscription_management_source_response_membership_upgrades_item.additional_properties = d
        return subscription_management_source_response_membership_upgrades_item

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
