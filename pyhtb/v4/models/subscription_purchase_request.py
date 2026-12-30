from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.source_subscription_three_d_secure_token import (
        SourceSubscriptionThreeDSecureToken,
    )


T = TypeVar("T", bound="SubscriptionPurchaseRequest")


@_attrs_define
class SubscriptionPurchaseRequest:
    """
    Attributes:
        billing_first_name (str | Unset):
        billing_last_name (str | Unset):
        billing_address1 (str | Unset):
        billing_city (str | Unset):
        billing_state (None | str | Unset):
        billing_postal_code (str | Unset):
        billing_country (str | Unset):
        billing_vat_number (None | str | Unset):
        billing_token (str | Unset):
        idempotency_key (str | Unset):
        payment_method (str | Unset):
        three_d_secure_action_result_token_id (SourceSubscriptionThreeDSecureToken | Unset): 3-D Secure token for the
            subscription payment.
        plan_code (str | Unset):
        currency (str | Unset):
        coupon_code (str | Unset):
        gift_card_code (str | Unset):
    """

    billing_first_name: str | Unset = UNSET
    billing_last_name: str | Unset = UNSET
    billing_address1: str | Unset = UNSET
    billing_city: str | Unset = UNSET
    billing_state: None | str | Unset = UNSET
    billing_postal_code: str | Unset = UNSET
    billing_country: str | Unset = UNSET
    billing_vat_number: None | str | Unset = UNSET
    billing_token: str | Unset = UNSET
    idempotency_key: str | Unset = UNSET
    payment_method: str | Unset = UNSET
    three_d_secure_action_result_token_id: (
        SourceSubscriptionThreeDSecureToken | Unset
    ) = UNSET
    plan_code: str | Unset = UNSET
    currency: str | Unset = UNSET
    coupon_code: str | Unset = UNSET
    gift_card_code: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        billing_first_name = self.billing_first_name

        billing_last_name = self.billing_last_name

        billing_address1 = self.billing_address1

        billing_city = self.billing_city

        billing_state: None | str | Unset
        if isinstance(self.billing_state, Unset):
            billing_state = UNSET
        else:
            billing_state = self.billing_state

        billing_postal_code = self.billing_postal_code

        billing_country = self.billing_country

        billing_vat_number: None | str | Unset
        if isinstance(self.billing_vat_number, Unset):
            billing_vat_number = UNSET
        else:
            billing_vat_number = self.billing_vat_number

        billing_token = self.billing_token

        idempotency_key = self.idempotency_key

        payment_method = self.payment_method

        three_d_secure_action_result_token_id: dict[str, Any] | Unset = UNSET
        if not isinstance(self.three_d_secure_action_result_token_id, Unset):
            three_d_secure_action_result_token_id = (
                self.three_d_secure_action_result_token_id.to_dict()
            )

        plan_code = self.plan_code

        currency = self.currency

        coupon_code = self.coupon_code

        gift_card_code = self.gift_card_code

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if billing_first_name is not UNSET:
            field_dict["billing_first_name"] = billing_first_name
        if billing_last_name is not UNSET:
            field_dict["billing_last_name"] = billing_last_name
        if billing_address1 is not UNSET:
            field_dict["billing_address1"] = billing_address1
        if billing_city is not UNSET:
            field_dict["billing_city"] = billing_city
        if billing_state is not UNSET:
            field_dict["billing_state"] = billing_state
        if billing_postal_code is not UNSET:
            field_dict["billing_postal_code"] = billing_postal_code
        if billing_country is not UNSET:
            field_dict["billing_country"] = billing_country
        if billing_vat_number is not UNSET:
            field_dict["billing_vat_number"] = billing_vat_number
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
        if plan_code is not UNSET:
            field_dict["plan_code"] = plan_code
        if currency is not UNSET:
            field_dict["currency"] = currency
        if coupon_code is not UNSET:
            field_dict["coupon_code"] = coupon_code
        if gift_card_code is not UNSET:
            field_dict["gift_card_code"] = gift_card_code

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.source_subscription_three_d_secure_token import (
            SourceSubscriptionThreeDSecureToken,
        )

        d = dict(src_dict)
        billing_first_name = d.pop("billing_first_name", UNSET)

        billing_last_name = d.pop("billing_last_name", UNSET)

        billing_address1 = d.pop("billing_address1", UNSET)

        billing_city = d.pop("billing_city", UNSET)

        def _parse_billing_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        billing_state = _parse_billing_state(d.pop("billing_state", UNSET))

        billing_postal_code = d.pop("billing_postal_code", UNSET)

        billing_country = d.pop("billing_country", UNSET)

        def _parse_billing_vat_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        billing_vat_number = _parse_billing_vat_number(
            d.pop("billing_vat_number", UNSET)
        )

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

        plan_code = d.pop("plan_code", UNSET)

        currency = d.pop("currency", UNSET)

        coupon_code = d.pop("coupon_code", UNSET)

        gift_card_code = d.pop("gift_card_code", UNSET)

        subscription_purchase_request = cls(
            billing_first_name=billing_first_name,
            billing_last_name=billing_last_name,
            billing_address1=billing_address1,
            billing_city=billing_city,
            billing_state=billing_state,
            billing_postal_code=billing_postal_code,
            billing_country=billing_country,
            billing_vat_number=billing_vat_number,
            billing_token=billing_token,
            idempotency_key=idempotency_key,
            payment_method=payment_method,
            three_d_secure_action_result_token_id=three_d_secure_action_result_token_id,
            plan_code=plan_code,
            currency=currency,
            coupon_code=coupon_code,
            gift_card_code=gift_card_code,
        )

        subscription_purchase_request.additional_properties = d
        return subscription_purchase_request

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
