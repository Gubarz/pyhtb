from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar(
    "T",
    bound="PublicProfileMachineProgressSourceResponseProfileMachineDifficultiesItem",
)


@_attrs_define
class PublicProfileMachineProgressSourceResponseProfileMachineDifficultiesItem:
    """
    Attributes:
        completion_percentage (float | Unset):
        name (str | Unset):
        owned_machines (int | Unset):
        total_machines (int | Unset):
    """

    completion_percentage: float | Unset = UNSET
    name: str | Unset = UNSET
    owned_machines: int | Unset = UNSET
    total_machines: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        completion_percentage = self.completion_percentage

        name = self.name

        owned_machines = self.owned_machines

        total_machines = self.total_machines

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if completion_percentage is not UNSET:
            field_dict["completion_percentage"] = completion_percentage
        if name is not UNSET:
            field_dict["name"] = name
        if owned_machines is not UNSET:
            field_dict["owned_machines"] = owned_machines
        if total_machines is not UNSET:
            field_dict["total_machines"] = total_machines

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        completion_percentage = d.pop("completion_percentage", UNSET)

        name = d.pop("name", UNSET)

        owned_machines = d.pop("owned_machines", UNSET)

        total_machines = d.pop("total_machines", UNSET)

        public_profile_machine_progress_source_response_profile_machine_difficulties_item = cls(
            completion_percentage=completion_percentage,
            name=name,
            owned_machines=owned_machines,
            total_machines=total_machines,
        )

        public_profile_machine_progress_source_response_profile_machine_difficulties_item.additional_properties = d
        return public_profile_machine_progress_source_response_profile_machine_difficulties_item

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
