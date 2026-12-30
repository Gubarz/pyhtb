from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.subscription_management_source_response_membership_upgrades_item_entitlements_content_mini_labs_item import (
        SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlementsContentMiniLabsItem,
    )
    from ..models.subscription_management_source_response_membership_upgrades_item_entitlements_content_pro_labs_item import (
        SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlementsContentProLabsItem,
    )


T = TypeVar(
    "T",
    bound="SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlementsContent",
)


@_attrs_define
class SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlementsContent:
    """
    Attributes:
        mini_labs (list[SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlementsContentMiniLabsItem] |
            Unset):
        pro_labs (list[SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlementsContentProLabsItem] |
            Unset):
    """

    mini_labs: (
        list[
            SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlementsContentMiniLabsItem
        ]
        | Unset
    ) = UNSET
    pro_labs: (
        list[
            SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlementsContentProLabsItem
        ]
        | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mini_labs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.mini_labs, Unset):
            mini_labs = []
            for mini_labs_item_data in self.mini_labs:
                mini_labs_item = mini_labs_item_data.to_dict()
                mini_labs.append(mini_labs_item)

        pro_labs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.pro_labs, Unset):
            pro_labs = []
            for pro_labs_item_data in self.pro_labs:
                pro_labs_item = pro_labs_item_data.to_dict()
                pro_labs.append(pro_labs_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if mini_labs is not UNSET:
            field_dict["mini_labs"] = mini_labs
        if pro_labs is not UNSET:
            field_dict["pro_labs"] = pro_labs

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.subscription_management_source_response_membership_upgrades_item_entitlements_content_mini_labs_item import (
            SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlementsContentMiniLabsItem,
        )
        from ..models.subscription_management_source_response_membership_upgrades_item_entitlements_content_pro_labs_item import (
            SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlementsContentProLabsItem,
        )

        d = dict(src_dict)
        _mini_labs = d.pop("mini_labs", UNSET)
        mini_labs: (
            list[
                SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlementsContentMiniLabsItem
            ]
            | Unset
        ) = UNSET
        if _mini_labs is not UNSET:
            mini_labs = []
            for mini_labs_item_data in _mini_labs:
                mini_labs_item = SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlementsContentMiniLabsItem.from_dict(
                    mini_labs_item_data
                )

                mini_labs.append(mini_labs_item)

        _pro_labs = d.pop("pro_labs", UNSET)
        pro_labs: (
            list[
                SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlementsContentProLabsItem
            ]
            | Unset
        ) = UNSET
        if _pro_labs is not UNSET:
            pro_labs = []
            for pro_labs_item_data in _pro_labs:
                pro_labs_item = SubscriptionManagementSourceResponseMembershipUpgradesItemEntitlementsContentProLabsItem.from_dict(
                    pro_labs_item_data
                )

                pro_labs.append(pro_labs_item)

        subscription_management_source_response_membership_upgrades_item_entitlements_content = cls(
            mini_labs=mini_labs,
            pro_labs=pro_labs,
        )

        subscription_management_source_response_membership_upgrades_item_entitlements_content.additional_properties = d
        return subscription_management_source_response_membership_upgrades_item_entitlements_content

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
