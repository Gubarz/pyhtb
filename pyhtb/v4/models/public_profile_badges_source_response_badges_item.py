from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.public_profile_badges_source_response_badges_item_pivot import (
        PublicProfileBadgesSourceResponseBadgesItemPivot,
    )


T = TypeVar("T", bound="PublicProfileBadgesSourceResponseBadgesItem")


@_attrs_define
class PublicProfileBadgesSourceResponseBadgesItem:
    """
    Attributes:
        description (str | Unset):
        icon (str | Unset):
        id (int | Unset):
        name (str | Unset):
        pivot (PublicProfileBadgesSourceResponseBadgesItemPivot | Unset):
    """

    description: str | Unset = UNSET
    icon: str | Unset = UNSET
    id: int | Unset = UNSET
    name: str | Unset = UNSET
    pivot: PublicProfileBadgesSourceResponseBadgesItemPivot | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        icon = self.icon

        id = self.id

        name = self.name

        pivot: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pivot, Unset):
            pivot = self.pivot.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if description is not UNSET:
            field_dict["description"] = description
        if icon is not UNSET:
            field_dict["icon"] = icon
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if pivot is not UNSET:
            field_dict["pivot"] = pivot

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.public_profile_badges_source_response_badges_item_pivot import (
            PublicProfileBadgesSourceResponseBadgesItemPivot,
        )

        d = dict(src_dict)
        description = d.pop("description", UNSET)

        icon = d.pop("icon", UNSET)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        _pivot = d.pop("pivot", UNSET)
        pivot: PublicProfileBadgesSourceResponseBadgesItemPivot | Unset
        if isinstance(_pivot, Unset):
            pivot = UNSET
        else:
            pivot = PublicProfileBadgesSourceResponseBadgesItemPivot.from_dict(_pivot)

        public_profile_badges_source_response_badges_item = cls(
            description=description,
            icon=icon,
            id=id,
            name=name,
            pivot=pivot,
        )

        public_profile_badges_source_response_badges_item.additional_properties = d
        return public_profile_badges_source_response_badges_item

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
