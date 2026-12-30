from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PublicProfileProlabProgressSourceResponseProfileProlabsItem")


@_attrs_define
class PublicProfileProlabProgressSourceResponseProfileProlabsItem:
    """
    Attributes:
        avatar (str | Unset):
        average_ratings (float | Unset):
        completion_percentage (int | Unset):
        id (int | Unset):
        identifier (str | Unset):
        mini (bool | Unset):
        name (str | Unset):
        owned_flags (int | Unset):
        total_flags (int | Unset):
        total_machines (int | Unset):
    """

    avatar: str | Unset = UNSET
    average_ratings: float | Unset = UNSET
    completion_percentage: int | Unset = UNSET
    id: int | Unset = UNSET
    identifier: str | Unset = UNSET
    mini: bool | Unset = UNSET
    name: str | Unset = UNSET
    owned_flags: int | Unset = UNSET
    total_flags: int | Unset = UNSET
    total_machines: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        avatar = self.avatar

        average_ratings = self.average_ratings

        completion_percentage = self.completion_percentage

        id = self.id

        identifier = self.identifier

        mini = self.mini

        name = self.name

        owned_flags = self.owned_flags

        total_flags = self.total_flags

        total_machines = self.total_machines

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if avatar is not UNSET:
            field_dict["avatar"] = avatar
        if average_ratings is not UNSET:
            field_dict["average_ratings"] = average_ratings
        if completion_percentage is not UNSET:
            field_dict["completion_percentage"] = completion_percentage
        if id is not UNSET:
            field_dict["id"] = id
        if identifier is not UNSET:
            field_dict["identifier"] = identifier
        if mini is not UNSET:
            field_dict["mini"] = mini
        if name is not UNSET:
            field_dict["name"] = name
        if owned_flags is not UNSET:
            field_dict["owned_flags"] = owned_flags
        if total_flags is not UNSET:
            field_dict["total_flags"] = total_flags
        if total_machines is not UNSET:
            field_dict["total_machines"] = total_machines

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        avatar = d.pop("avatar", UNSET)

        average_ratings = d.pop("average_ratings", UNSET)

        completion_percentage = d.pop("completion_percentage", UNSET)

        id = d.pop("id", UNSET)

        identifier = d.pop("identifier", UNSET)

        mini = d.pop("mini", UNSET)

        name = d.pop("name", UNSET)

        owned_flags = d.pop("owned_flags", UNSET)

        total_flags = d.pop("total_flags", UNSET)

        total_machines = d.pop("total_machines", UNSET)

        public_profile_prolab_progress_source_response_profile_prolabs_item = cls(
            avatar=avatar,
            average_ratings=average_ratings,
            completion_percentage=completion_percentage,
            id=id,
            identifier=identifier,
            mini=mini,
            name=name,
            owned_flags=owned_flags,
            total_flags=total_flags,
            total_machines=total_machines,
        )

        public_profile_prolab_progress_source_response_profile_prolabs_item.additional_properties = d
        return public_profile_prolab_progress_source_response_profile_prolabs_item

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
