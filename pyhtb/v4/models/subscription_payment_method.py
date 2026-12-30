from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SubscriptionPaymentMethod")


@_attrs_define
class SubscriptionPaymentMethod:
    """
    Attributes:
        type_ (str | Unset):
        card_type (str | Unset):
        last_four (str | Unset):
        exp_month (Any | Unset):
        exp_year (Any | Unset):
    """

    type_: str | Unset = UNSET
    card_type: str | Unset = UNSET
    last_four: str | Unset = UNSET
    exp_month: Any | Unset = UNSET
    exp_year: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        card_type = self.card_type

        last_four = self.last_four

        exp_month = self.exp_month

        exp_year = self.exp_year

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_
        if card_type is not UNSET:
            field_dict["card_type"] = card_type
        if last_four is not UNSET:
            field_dict["last_four"] = last_four
        if exp_month is not UNSET:
            field_dict["exp_month"] = exp_month
        if exp_year is not UNSET:
            field_dict["exp_year"] = exp_year

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = d.pop("type", UNSET)

        card_type = d.pop("card_type", UNSET)

        last_four = d.pop("last_four", UNSET)

        exp_month = d.pop("exp_month", UNSET)

        exp_year = d.pop("exp_year", UNSET)

        subscription_payment_method = cls(
            type_=type_,
            card_type=card_type,
            last_four=last_four,
            exp_month=exp_month,
            exp_year=exp_year,
        )

        subscription_payment_method.additional_properties = d
        return subscription_payment_method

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
