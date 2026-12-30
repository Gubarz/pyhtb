from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProLabResetRequest")


@_attrs_define
class ProLabResetRequest:
    """
    Attributes:
        area (str | Unset): Name of the selected reset area.
        machine (float | Unset): ID of the machine to reset.
        description (str | Unset): Reason for requesting the reset.
    """

    area: str | Unset = UNSET
    machine: float | Unset = UNSET
    description: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        area = self.area

        machine = self.machine

        description = self.description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if area is not UNSET:
            field_dict["area"] = area
        if machine is not UNSET:
            field_dict["machine"] = machine
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        area = d.pop("area", UNSET)

        machine = d.pop("machine", UNSET)

        description = d.pop("description", UNSET)

        pro_lab_reset_request = cls(
            area=area,
            machine=machine,
            description=description,
        )

        pro_lab_reset_request.additional_properties = d
        return pro_lab_reset_request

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
