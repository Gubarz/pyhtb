from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.season_active_content_item import SeasonActiveContentItem
    from ..models.season_active_defensive_content import SeasonActiveDefensiveContent


T = TypeVar("T", bound="SeasonActiveContentResponseData")


@_attrs_define
class SeasonActiveContentResponseData:
    """
    Attributes:
        blue (None | SeasonActiveDefensiveContent | Unset):
        red (SeasonActiveContentItem | Unset): Active offensive seasonal content.
    """

    blue: None | SeasonActiveDefensiveContent | Unset = UNSET
    red: SeasonActiveContentItem | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.season_active_defensive_content import (
            SeasonActiveDefensiveContent,
        )

        blue: dict[str, Any] | None | Unset
        if isinstance(self.blue, Unset):
            blue = UNSET
        elif isinstance(self.blue, SeasonActiveDefensiveContent):
            blue = self.blue.to_dict()
        else:
            blue = self.blue

        red: dict[str, Any] | Unset = UNSET
        if not isinstance(self.red, Unset):
            red = self.red.to_dict()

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
        from ..models.season_active_content_item import SeasonActiveContentItem
        from ..models.season_active_defensive_content import (
            SeasonActiveDefensiveContent,
        )

        d = dict(src_dict)

        def _parse_blue(data: object) -> None | SeasonActiveDefensiveContent | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                blue_type_0 = SeasonActiveDefensiveContent.from_dict(data)

                return blue_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SeasonActiveDefensiveContent | Unset, data)

        blue = _parse_blue(d.pop("blue", UNSET))

        _red = d.pop("red", UNSET)
        red: SeasonActiveContentItem | Unset
        if isinstance(_red, Unset):
            red = UNSET
        else:
            red = SeasonActiveContentItem.from_dict(_red)

        season_active_content_response_data = cls(
            blue=blue,
            red=red,
        )

        season_active_content_response_data.additional_properties = d
        return season_active_content_response_data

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
