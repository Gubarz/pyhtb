from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar(
    "T", bound="PublicProfileFortressProgressSourceResponseProfileFortressesItem"
)


@_attrs_define
class PublicProfileFortressProgressSourceResponseProfileFortressesItem:
    """
    Attributes:
        avatar (str | Unset):
        completion_percentage (int | Unset):
        id (int | Unset):
        name (str | Unset):
        owned_flags (int | Unset):
        total_flags (int | Unset):
    """

    avatar: str | Unset = UNSET
    completion_percentage: int | Unset = UNSET
    id: int | Unset = UNSET
    name: str | Unset = UNSET
    owned_flags: int | Unset = UNSET
    total_flags: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        avatar = self.avatar

        completion_percentage = self.completion_percentage

        id = self.id

        name = self.name

        owned_flags = self.owned_flags

        total_flags = self.total_flags

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if avatar is not UNSET:
            field_dict["avatar"] = avatar
        if completion_percentage is not UNSET:
            field_dict["completion_percentage"] = completion_percentage
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if owned_flags is not UNSET:
            field_dict["owned_flags"] = owned_flags
        if total_flags is not UNSET:
            field_dict["total_flags"] = total_flags

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        avatar = d.pop("avatar", UNSET)

        completion_percentage = d.pop("completion_percentage", UNSET)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        owned_flags = d.pop("owned_flags", UNSET)

        total_flags = d.pop("total_flags", UNSET)

        public_profile_fortress_progress_source_response_profile_fortresses_item = cls(
            avatar=avatar,
            completion_percentage=completion_percentage,
            id=id,
            name=name,
            owned_flags=owned_flags,
            total_flags=total_flags,
        )

        public_profile_fortress_progress_source_response_profile_fortresses_item.additional_properties = d
        return public_profile_fortress_progress_source_response_profile_fortresses_item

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
