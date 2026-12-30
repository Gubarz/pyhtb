from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.season_content_item import SeasonContentItem
    from ..models.season_defensive_content_item import SeasonDefensiveContentItem


T = TypeVar("T", bound="SeasonContentResponseData")


@_attrs_define
class SeasonContentResponseData:
    """
    Attributes:
        blue (list[SeasonDefensiveContentItem] | Unset):
        red (list[SeasonContentItem] | Unset):
    """

    blue: list[SeasonDefensiveContentItem] | Unset = UNSET
    red: list[SeasonContentItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        blue: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.blue, Unset):
            blue = []
            for blue_item_data in self.blue:
                blue_item = blue_item_data.to_dict()
                blue.append(blue_item)

        red: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.red, Unset):
            red = []
            for red_item_data in self.red:
                red_item = red_item_data.to_dict()
                red.append(red_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if blue is not UNSET:
            field_dict["blue"] = blue
        if red is not UNSET:
            field_dict["red"] = red

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.season_content_item import SeasonContentItem
        from ..models.season_defensive_content_item import SeasonDefensiveContentItem

        d = dict(src_dict)
        _blue = d.pop("blue", UNSET)
        blue: list[SeasonDefensiveContentItem] | Unset = UNSET
        if _blue is not UNSET:
            blue = []
            for blue_item_data in _blue:
                blue_item = SeasonDefensiveContentItem.from_dict(blue_item_data)

                blue.append(blue_item)

        _red = d.pop("red", UNSET)
        red: list[SeasonContentItem] | Unset = UNSET
        if _red is not UNSET:
            red = []
            for red_item_data in _red:
                red_item = SeasonContentItem.from_dict(red_item_data)

                red.append(red_item)

        season_content_response_data = cls(
            blue=blue,
            red=red,
        )

        season_content_response_data.additional_properties = d
        return season_content_response_data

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
