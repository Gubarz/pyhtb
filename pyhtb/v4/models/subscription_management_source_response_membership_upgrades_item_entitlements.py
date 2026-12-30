from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.subscription_management_source_response_membership_upgrades_item_entitlements_content import (
        SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlementsContent,
    )


T = TypeVar(
    "T", bound="SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlements"
)


@_attrs_define
class SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlements:
    """
    Attributes:
        summary (str | Unset):
        content (SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlementsContent | Unset):
    """

    summary: str | Unset = UNSET
    content: (
        SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlementsContent
        | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        summary = self.summary

        content: dict[str, Any] | Unset = UNSET
        if not isinstance(self.content, Unset):
            content = self.content.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if summary is not UNSET:
            field_dict["summary"] = summary
        if content is not UNSET:
            field_dict["content"] = content

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.subscription_management_source_response_membership_upgrades_item_entitlements_content import (
            SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlementsContent,
        )

        d = dict(src_dict)
        summary = d.pop("summary", UNSET)

        _content = d.pop("content", UNSET)
        content: (
            SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlementsContent
            | Unset
        )
        if isinstance(_content, Unset):
            content = UNSET
        else:
            content = SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlementsContent.from_dict(
                _content
            )

        subscription_management_source_response_membership_upgrades_item_entitlements = cls(
            summary=summary,
            content=content,
        )

        subscription_management_source_response_membership_upgrades_item_entitlements.additional_properties = d
        return subscription_management_source_response_membership_upgrades_item_entitlements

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
