from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.public_profile_badges_source_response_badges_item import (
        PublicProfileBadgesSourceResponseBadgesItem,
    )


T = TypeVar("T", bound="PublicProfileBadgesSourceResponse")


@_attrs_define
class PublicProfileBadgesSourceResponse:
    """Public profile badges.

    Attributes:
        badges (list[PublicProfileBadgesSourceResponseBadgesItem] | Unset):
    """

    badges: list[PublicProfileBadgesSourceResponseBadgesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        badges: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.badges, Unset):
            badges = []
            for badges_item_data in self.badges:
                badges_item = badges_item_data.to_dict()
                badges.append(badges_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if badges is not UNSET:
            field_dict["badges"] = badges

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.public_profile_badges_source_response_badges_item import (
            PublicProfileBadgesSourceResponseBadgesItem,
        )

        d = dict(src_dict)
        _badges = d.pop("badges", UNSET)
        badges: list[PublicProfileBadgesSourceResponseBadgesItem] | Unset = UNSET
        if _badges is not UNSET:
            badges = []
            for badges_item_data in _badges:
                badges_item = PublicProfileBadgesSourceResponseBadgesItem.from_dict(
                    badges_item_data
                )

                badges.append(badges_item)

        public_profile_badges_source_response = cls(
            badges=badges,
        )

        public_profile_badges_source_response.additional_properties = d
        return public_profile_badges_source_response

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
