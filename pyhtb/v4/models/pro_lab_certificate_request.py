from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProLabCertificateRequest")


@_attrs_define
class ProLabCertificateRequest:
    """
    Attributes:
        name (str | Unset): Name to place on the certificate.
        name_confirmation (str | Unset): Confirmation of the certificate name.
        confirm (bool | Unset): Whether the user confirms the certificate name.
    """

    name: str | Unset = UNSET
    name_confirmation: str | Unset = UNSET
    confirm: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        name_confirmation = self.name_confirmation

        confirm = self.confirm

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if name_confirmation is not UNSET:
            field_dict["name_confirmation"] = name_confirmation
        if confirm is not UNSET:
            field_dict["confirm"] = confirm

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        name_confirmation = d.pop("name_confirmation", UNSET)

        confirm = d.pop("confirm", UNSET)

        pro_lab_certificate_request = cls(
            name=name,
            name_confirmation=name_confirmation,
            confirm=confirm,
        )

        pro_lab_certificate_request.additional_properties = d
        return pro_lab_certificate_request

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
