from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar(
    "T",
    bound="SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlementsContentMiniLabsItem",
)


@_attrs_define
class SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlementsContentMiniLabsItem:
    """
    Attributes:
        avatar (str | Unset):
        content_id (str | Unset):
        id (int | Unset):
        name (str | Unset):
    """

    avatar: str | Unset = UNSET
    content_id: str | Unset = UNSET
    id: int | Unset = UNSET
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        avatar = self.avatar

        content_id = self.content_id

        id = self.id

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if avatar is not UNSET:
            field_dict["avatar"] = avatar
        if content_id is not UNSET:
            field_dict["content_id"] = content_id
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        avatar = d.pop("avatar", UNSET)

        content_id = d.pop("content_id", UNSET)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        subscription_management_source_response_membership_upgrades_item_entitlements_content_mini_labs_item = cls(
            avatar=avatar,
            content_id=content_id,
            id=id,
            name=name,
        )

        subscription_management_source_response_membership_upgrades_item_entitlements_content_mini_labs_item.additional_properties = d
        return subscription_management_source_response_membership_upgrades_item_entitlements_content_mini_labs_item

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
