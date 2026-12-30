from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.source_subscription_three_d_secure_token import (
        SourceSubscriptionThreeDSecureToken,
    )


T = TypeVar("T", bound="SourceSubscriptionUpgradeRequest")


@_attrs_define
class SourceSubscriptionUpgradeRequest:
    """Subscription upgrade.

    Attributes:
        three_d_secure_action_result_token_id (SourceSubscriptionThreeDSecureToken | Unset): 3-D Secure token for the
            subscription payment.
    """

    three_d_secure_action_result_token_id: (
        SourceSubscriptionThreeDSecureToken | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        three_d_secure_action_result_token_id: dict[str, Any] | Unset = UNSET
        if not isinstance(self.three_d_secure_action_result_token_id, Unset):
            three_d_secure_action_result_token_id = (
                self.three_d_secure_action_result_token_id.to_dict()
            )

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if three_d_secure_action_result_token_id is not UNSET:
            field_dict["three_d_secure_action_result_token_id"] = (
                three_d_secure_action_result_token_id
            )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.source_subscription_three_d_secure_token import (
            SourceSubscriptionThreeDSecureToken,
        )

        d = dict(src_dict)
        _three_d_secure_action_result_token_id = d.pop(
            "three_d_secure_action_result_token_id", UNSET
        )
        three_d_secure_action_result_token_id: (
            SourceSubscriptionThreeDSecureToken | Unset
        )
        if isinstance(_three_d_secure_action_result_token_id, Unset):
            three_d_secure_action_result_token_id = UNSET
        else:
            three_d_secure_action_result_token_id = (
                SourceSubscriptionThreeDSecureToken.from_dict(
                    _three_d_secure_action_result_token_id
                )
            )

        source_subscription_upgrade_request = cls(
            three_d_secure_action_result_token_id=three_d_secure_action_result_token_id,
        )

        source_subscription_upgrade_request.additional_properties = d
        return source_subscription_upgrade_request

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
