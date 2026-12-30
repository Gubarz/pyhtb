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


T = TypeVar("T", bound="SubscriptionPaymentFields")


@_attrs_define
class SubscriptionPaymentFields:
    """
    Attributes:
        billing_token (str | Unset):
        idempotency_key (str | Unset):
        payment_method (str | Unset):
        three_d_secure_action_result_token_id (SourceSubscriptionThreeDSecureToken | Unset): 3-D Secure token for the
            subscription payment.
    """

    billing_token: str | Unset = UNSET
    idempotency_key: str | Unset = UNSET
    payment_method: str | Unset = UNSET
    three_d_secure_action_result_token_id: (
        SourceSubscriptionThreeDSecureToken | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        billing_token = self.billing_token

        idempotency_key = self.idempotency_key

        payment_method = self.payment_method

        three_d_secure_action_result_token_id: dict[str, Any] | Unset = UNSET
        if not isinstance(self.three_d_secure_action_result_token_id, Unset):
            three_d_secure_action_result_token_id = (
                self.three_d_secure_action_result_token_id.to_dict()
            )

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if billing_token is not UNSET:
            field_dict["billing_token"] = billing_token
        if idempotency_key is not UNSET:
            field_dict["idempotency_key"] = idempotency_key
        if payment_method is not UNSET:
            field_dict["payment_method"] = payment_method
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
        billing_token = d.pop("billing_token", UNSET)

        idempotency_key = d.pop("idempotency_key", UNSET)

        payment_method = d.pop("payment_method", UNSET)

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

        subscription_payment_fields = cls(
            billing_token=billing_token,
            idempotency_key=idempotency_key,
            payment_method=payment_method,
            three_d_secure_action_result_token_id=three_d_secure_action_result_token_id,
        )

        subscription_payment_fields.additional_properties = d
        return subscription_payment_fields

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
