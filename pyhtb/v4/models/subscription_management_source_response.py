from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.subscription_management_source_response_membership import (
        SubscriptionManagementSourceResponseMembership,
    )
    from ..models.subscription_management_source_response_prolabs import (
        SubscriptionManagementSourceResponseProlabs,
    )


T = TypeVar("T", bound="SubscriptionManagementSourceResponse")


@_attrs_define
class SubscriptionManagementSourceResponse:
    """Subscription management.

    Attributes:
        membership (SubscriptionManagementSourceResponseMembership | Unset):
        prolabs (SubscriptionManagementSourceResponseProlabs | Unset):
    """

    membership: SubscriptionManagementSourceResponseMembership | Unset = UNSET
    prolabs: SubscriptionManagementSourceResponseProlabs | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        membership: dict[str, Any] | Unset = UNSET
        if not isinstance(self.membership, Unset):
            membership = self.membership.to_dict()

        prolabs: dict[str, Any] | Unset = UNSET
        if not isinstance(self.prolabs, Unset):
            prolabs = self.prolabs.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if membership is not UNSET:
            field_dict["membership"] = membership
        if prolabs is not UNSET:
            field_dict["prolabs"] = prolabs

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.subscription_management_source_response_membership import (
            SubscriptionManagementSourceResponseMembership,
        )
        from ..models.subscription_management_source_response_prolabs import (
            SubscriptionManagementSourceResponseProlabs,
        )

        d = dict(src_dict)
        _membership = d.pop("membership", UNSET)
        membership: SubscriptionManagementSourceResponseMembership | Unset
        if isinstance(_membership, Unset):
            membership = UNSET
        else:
            membership = SubscriptionManagementSourceResponseMembership.from_dict(
                _membership
            )

        _prolabs = d.pop("prolabs", UNSET)
        prolabs: SubscriptionManagementSourceResponseProlabs | Unset
        if isinstance(_prolabs, Unset):
            prolabs = UNSET
        else:
            prolabs = SubscriptionManagementSourceResponseProlabs.from_dict(_prolabs)

        subscription_management_source_response = cls(
            membership=membership,
            prolabs=prolabs,
        )

        subscription_management_source_response.additional_properties = d
        return subscription_management_source_response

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
