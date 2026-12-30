from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineFlagRating")


@_attrs_define
class MachineFlagRating:
    """
    Attributes:
        machine_id (Any | Unset): Machine ID. Matches the machine ID in the path.
        type_ (Any | Unset): Task type.
        difficulty (float | Unset): Task difficulty rating.
    """

    machine_id: Any | Unset = UNSET
    type_: Any | Unset = UNSET
    difficulty: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        machine_id = self.machine_id

        type_ = self.type_

        difficulty = self.difficulty

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if machine_id is not UNSET:
            field_dict["machineId"] = machine_id
        if type_ is not UNSET:
            field_dict["type"] = type_
        if difficulty is not UNSET:
            field_dict["difficulty"] = difficulty

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        machine_id = d.pop("machineId", UNSET)

        type_ = d.pop("type", UNSET)

        difficulty = d.pop("difficulty", UNSET)

        machine_flag_rating = cls(
            machine_id=machine_id,
            type_=type_,
            difficulty=difficulty,
        )

        machine_flag_rating.additional_properties = d
        return machine_flag_rating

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
