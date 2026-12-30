from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.subscription_balance_source_response_balances import (
        SubscriptionBalanceSourceResponseBalances,
    )


T = TypeVar("T", bound="SubscriptionBalanceSourceResponse")


@_attrs_define
class SubscriptionBalanceSourceResponse:
    """Subscription balance.

    Attributes:
        balances (SubscriptionBalanceSourceResponseBalances | Unset):
        default_currency (str | Unset):
    """

    balances: SubscriptionBalanceSourceResponseBalances | Unset = UNSET
    default_currency: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        balances: dict[str, Any] | Unset = UNSET
        if not isinstance(self.balances, Unset):
            balances = self.balances.to_dict()

        default_currency = self.default_currency

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if balances is not UNSET:
            field_dict["balances"] = balances
        if default_currency is not UNSET:
            field_dict["default_currency"] = default_currency

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.subscription_balance_source_response_balances import (
            SubscriptionBalanceSourceResponseBalances,
        )

        d = dict(src_dict)
        _balances = d.pop("balances", UNSET)
        balances: SubscriptionBalanceSourceResponseBalances | Unset
        if isinstance(_balances, Unset):
            balances = UNSET
        else:
            balances = SubscriptionBalanceSourceResponseBalances.from_dict(_balances)

        default_currency = d.pop("default_currency", UNSET)

        subscription_balance_source_response = cls(
            balances=balances,
            default_currency=default_currency,
        )

        subscription_balance_source_response.additional_properties = d
        return subscription_balance_source_response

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
