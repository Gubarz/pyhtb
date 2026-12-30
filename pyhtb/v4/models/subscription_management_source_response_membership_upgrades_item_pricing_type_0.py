from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar(
    "T", bound="SubscriptionManagementSourceResponseMembershipUpgradesItemPricingType0"
)


@_attrs_define
class SubscriptionManagementSourceResponseMembershipUpgradesItemPricingType0:
    """
    Attributes:
        currency (str | Unset):
        tax_rate (float | Unset):
        tax_included (bool | Unset):
        per_period (int | Unset):
        setup (int | Unset):
    """

    currency: str | Unset = UNSET
    tax_rate: float | Unset = UNSET
    tax_included: bool | Unset = UNSET
    per_period: int | Unset = UNSET
    setup: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        currency = self.currency

        tax_rate = self.tax_rate

        tax_included = self.tax_included

        per_period = self.per_period

        setup = self.setup

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if currency is not UNSET:
            field_dict["currency"] = currency
        if tax_rate is not UNSET:
            field_dict["tax_rate"] = tax_rate
        if tax_included is not UNSET:
            field_dict["tax_included"] = tax_included
        if per_period is not UNSET:
            field_dict["per_period"] = per_period
        if setup is not UNSET:
            field_dict["setup"] = setup

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        currency = d.pop("currency", UNSET)

        tax_rate = d.pop("tax_rate", UNSET)

        tax_included = d.pop("tax_included", UNSET)

        per_period = d.pop("per_period", UNSET)

        setup = d.pop("setup", UNSET)

        subscription_management_source_response_membership_upgrades_item_pricing_type_0 = cls(
            currency=currency,
            tax_rate=tax_rate,
            tax_included=tax_included,
            per_period=per_period,
            setup=setup,
        )

        subscription_management_source_response_membership_upgrades_item_pricing_type_0.additional_properties = d
        return subscription_management_source_response_membership_upgrades_item_pricing_type_0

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
