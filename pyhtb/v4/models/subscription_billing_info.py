from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.subscription_billing_details import SubscriptionBillingDetails
    from ..models.subscription_payment_method import SubscriptionPaymentMethod


T = TypeVar("T", bound="SubscriptionBillingInfo")


@_attrs_define
class SubscriptionBillingInfo:
    """
    Attributes:
        billing_details (SubscriptionBillingDetails | Unset):
        payment_method (SubscriptionPaymentMethod | Unset):
    """

    billing_details: SubscriptionBillingDetails | Unset = UNSET
    payment_method: SubscriptionPaymentMethod | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        billing_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.billing_details, Unset):
            billing_details = self.billing_details.to_dict()

        payment_method: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payment_method, Unset):
            payment_method = self.payment_method.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if billing_details is not UNSET:
            field_dict["billing_details"] = billing_details
        if payment_method is not UNSET:
            field_dict["payment_method"] = payment_method

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.subscription_billing_details import SubscriptionBillingDetails
        from ..models.subscription_payment_method import SubscriptionPaymentMethod

        d = dict(src_dict)
        _billing_details = d.pop("billing_details", UNSET)
        billing_details: SubscriptionBillingDetails | Unset
        if isinstance(_billing_details, Unset):
            billing_details = UNSET
        else:
            billing_details = SubscriptionBillingDetails.from_dict(_billing_details)

        _payment_method = d.pop("payment_method", UNSET)
        payment_method: SubscriptionPaymentMethod | Unset
        if isinstance(_payment_method, Unset):
            payment_method = UNSET
        else:
            payment_method = SubscriptionPaymentMethod.from_dict(_payment_method)

        subscription_billing_info = cls(
            billing_details=billing_details,
            payment_method=payment_method,
        )

        subscription_billing_info.additional_properties = d
        return subscription_billing_info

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
