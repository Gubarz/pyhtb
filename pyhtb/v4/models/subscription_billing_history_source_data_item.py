from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SubscriptionBillingHistorySourceDataItem")


@_attrs_define
class SubscriptionBillingHistorySourceDataItem:
    """An invoice in the subscription billing history.

    Attributes:
        amount (int | None | Unset):
        date (str | Unset):
        description (str | Unset):
        pdf_url (str | Unset):
        quaderno_invoice_id (str | Unset):
    """

    amount: int | None | Unset = UNSET
    date: str | Unset = UNSET
    description: str | Unset = UNSET
    pdf_url: str | Unset = UNSET
    quaderno_invoice_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount: int | None | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        date = self.date

        description = self.description

        pdf_url = self.pdf_url

        quaderno_invoice_id = self.quaderno_invoice_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if amount is not UNSET:
            field_dict["amount"] = amount
        if date is not UNSET:
            field_dict["date"] = date
        if description is not UNSET:
            field_dict["description"] = description
        if pdf_url is not UNSET:
            field_dict["pdf_url"] = pdf_url
        if quaderno_invoice_id is not UNSET:
            field_dict["quaderno_invoice_id"] = quaderno_invoice_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_amount(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        date = d.pop("date", UNSET)

        description = d.pop("description", UNSET)

        pdf_url = d.pop("pdf_url", UNSET)

        quaderno_invoice_id = d.pop("quaderno_invoice_id", UNSET)

        subscription_billing_history_source_data_item = cls(
            amount=amount,
            date=date,
            description=description,
            pdf_url=pdf_url,
            quaderno_invoice_id=quaderno_invoice_id,
        )

        subscription_billing_history_source_data_item.additional_properties = d
        return subscription_billing_history_source_data_item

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
