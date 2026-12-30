from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineMatrixRatings")


@_attrs_define
class MachineMatrixRatings:
    """
    Attributes:
        real (float | Unset): Real-world relevance rating.
        cve (float | Unset): CVE rating.
        enum (float | Unset): Enumeration difficulty rating.
        machine_id (Any | Unset): Machine ID.
    """

    real: float | Unset = UNSET
    cve: float | Unset = UNSET
    enum: float | Unset = UNSET
    machine_id: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        real = self.real

        cve = self.cve

        enum = self.enum

        machine_id = self.machine_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if real is not UNSET:
            field_dict["real"] = real
        if cve is not UNSET:
            field_dict["cve"] = cve
        if enum is not UNSET:
            field_dict["enum"] = enum
        if machine_id is not UNSET:
            field_dict["machine_id"] = machine_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        real = d.pop("real", UNSET)

        cve = d.pop("cve", UNSET)

        enum = d.pop("enum", UNSET)

        machine_id = d.pop("machine_id", UNSET)

        machine_matrix_ratings = cls(
            real=real,
            cve=cve,
            enum=enum,
            machine_id=machine_id,
        )

        machine_matrix_ratings.additional_properties = d
        return machine_matrix_ratings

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
