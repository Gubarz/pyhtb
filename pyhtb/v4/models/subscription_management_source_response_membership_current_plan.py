from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SubscriptionManagementSourceResponseMembershipCurrentPlan")


@_attrs_define
class SubscriptionManagementSourceResponseMembershipCurrentPlan:
    """
    Attributes:
        name (str | Unset):
        pricing (Any | Unset):
        recurly_plan (None | str | Unset):
        type_ (str | Unset):
    """

    name: str | Unset = UNSET
    pricing: Any | Unset = UNSET
    recurly_plan: None | str | Unset = UNSET
    type_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        pricing = self.pricing

        recurly_plan: None | str | Unset
        if isinstance(self.recurly_plan, Unset):
            recurly_plan = UNSET
        else:
            recurly_plan = self.recurly_plan

        type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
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
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        pricing = d.pop("pricing", UNSET)

        def _parse_recurly_plan(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        recurly_plan = _parse_recurly_plan(d.pop("recurlyPlan", UNSET))

        type_ = d.pop("type", UNSET)

        subscription_management_source_response_membership_current_plan = cls(
            name=name,
            pricing=pricing,
            recurly_plan=recurly_plan,
            type_=type_,
        )

        subscription_management_source_response_membership_current_plan.additional_properties = d
        return subscription_management_source_response_membership_current_plan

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
