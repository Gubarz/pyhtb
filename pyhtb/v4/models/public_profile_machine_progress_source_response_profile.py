from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.public_profile_machine_progress_source_response_profile_machine_difficulties_item import (
        PublicProfileMachineProgressSourceResponseProfileMachineDifficultiesItem,
    )
    from ..models.public_profile_machine_progress_source_response_profile_machine_os_item import (
        PublicProfileMachineProgressSourceResponseProfileMachineOsItem,
    )
    from ..models.public_profile_machine_progress_source_response_profile_machine_owns import (
        PublicProfileMachineProgressSourceResponseProfileMachineOwns,
    )


T = TypeVar("T", bound="PublicProfileMachineProgressSourceResponseProfile")


@_attrs_define
class PublicProfileMachineProgressSourceResponseProfile:
    """
    Attributes:
        machine_difficulties (list[PublicProfileMachineProgressSourceResponseProfileMachineDifficultiesItem] | Unset):
        machine_os (list[PublicProfileMachineProgressSourceResponseProfileMachineOsItem] | Unset):
        machine_owns (PublicProfileMachineProgressSourceResponseProfileMachineOwns | Unset):
        solved_tasks (int | Unset):
        total_bloods (int | Unset):
    """

    machine_difficulties: (
        list[PublicProfileMachineProgressSourceResponseProfileMachineDifficultiesItem]
        | Unset
    ) = UNSET
    machine_os: (
        list[PublicProfileMachineProgressSourceResponseProfileMachineOsItem] | Unset
    ) = UNSET
    machine_owns: (
        PublicProfileMachineProgressSourceResponseProfileMachineOwns | Unset
    ) = UNSET
    solved_tasks: int | Unset = UNSET
    total_bloods: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        machine_difficulties: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.machine_difficulties, Unset):
            machine_difficulties = []
            for machine_difficulties_item_data in self.machine_difficulties:
                machine_difficulties_item = machine_difficulties_item_data.to_dict()
                machine_difficulties.append(machine_difficulties_item)

        machine_os: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.machine_os, Unset):
            machine_os = []
            for machine_os_item_data in self.machine_os:
                machine_os_item = machine_os_item_data.to_dict()
                machine_os.append(machine_os_item)

        machine_owns: dict[str, Any] | Unset = UNSET
        if not isinstance(self.machine_owns, Unset):
            machine_owns = self.machine_owns.to_dict()

        solved_tasks = self.solved_tasks

        total_bloods = self.total_bloods

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if machine_difficulties is not UNSET:
            field_dict["machine_difficulties"] = machine_difficulties
        if machine_os is not UNSET:
            field_dict["machine_os"] = machine_os
        if machine_owns is not UNSET:
            field_dict["machine_owns"] = machine_owns
        if solved_tasks is not UNSET:
            field_dict["solved_tasks"] = solved_tasks
        if total_bloods is not UNSET:
            field_dict["total_bloods"] = total_bloods

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.public_profile_machine_progress_source_response_profile_machine_difficulties_item import (
            PublicProfileMachineProgressSourceResponseProfileMachineDifficultiesItem,
        )
        from ..models.public_profile_machine_progress_source_response_profile_machine_os_item import (
            PublicProfileMachineProgressSourceResponseProfileMachineOsItem,
        )
        from ..models.public_profile_machine_progress_source_response_profile_machine_owns import (
            PublicProfileMachineProgressSourceResponseProfileMachineOwns,
        )

        d = dict(src_dict)
        _machine_difficulties = d.pop("machine_difficulties", UNSET)
        machine_difficulties: (
            list[
                PublicProfileMachineProgressSourceResponseProfileMachineDifficultiesItem
            ]
            | Unset
        ) = UNSET
        if _machine_difficulties is not UNSET:
            machine_difficulties = []
            for machine_difficulties_item_data in _machine_difficulties:
                machine_difficulties_item = PublicProfileMachineProgressSourceResponseProfileMachineDifficultiesItem.from_dict(
                    machine_difficulties_item_data
                )

                machine_difficulties.append(machine_difficulties_item)

        _machine_os = d.pop("machine_os", UNSET)
        machine_os: (
            list[PublicProfileMachineProgressSourceResponseProfileMachineOsItem] | Unset
        ) = UNSET
        if _machine_os is not UNSET:
            machine_os = []
            for machine_os_item_data in _machine_os:
                machine_os_item = PublicProfileMachineProgressSourceResponseProfileMachineOsItem.from_dict(
                    machine_os_item_data
                )

                machine_os.append(machine_os_item)

        _machine_owns = d.pop("machine_owns", UNSET)
        machine_owns: (
            PublicProfileMachineProgressSourceResponseProfileMachineOwns | Unset
        )
        if isinstance(_machine_owns, Unset):
            machine_owns = UNSET
        else:
            machine_owns = (
                PublicProfileMachineProgressSourceResponseProfileMachineOwns.from_dict(
                    _machine_owns
                )
            )

        solved_tasks = d.pop("solved_tasks", UNSET)

        total_bloods = d.pop("total_bloods", UNSET)

        public_profile_machine_progress_source_response_profile = cls(
            machine_difficulties=machine_difficulties,
            machine_os=machine_os,
            machine_owns=machine_owns,
            solved_tasks=solved_tasks,
            total_bloods=total_bloods,
        )

        public_profile_machine_progress_source_response_profile.additional_properties = d
        return public_profile_machine_progress_source_response_profile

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
