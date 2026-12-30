from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.season_defensive_user_progress import SeasonDefensiveUserProgress
    from ..models.season_offensive_user_progress import SeasonOffensiveUserProgress
    from ..models.season_user_progress import SeasonUserProgress


T = TypeVar("T", bound="SeasonUserRankResponseData")


@_attrs_define
class SeasonUserRankResponseData:
    """
    Attributes:
        blue (SeasonDefensiveUserProgress | Unset): Defensive league ranking and season progress.
        purple (None | SeasonUserProgress | Unset):
        red (SeasonOffensiveUserProgress | Unset): Offensive league ranking and season progress.
    """

    blue: SeasonDefensiveUserProgress | Unset = UNSET
    purple: None | SeasonUserProgress | Unset = UNSET
    red: SeasonOffensiveUserProgress | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.season_user_progress import SeasonUserProgress

        blue: dict[str, Any] | Unset = UNSET
        if not isinstance(self.blue, Unset):
            blue = self.blue.to_dict()

        purple: dict[str, Any] | None | Unset
        if isinstance(self.purple, Unset):
            purple = UNSET
        elif isinstance(self.purple, SeasonUserProgress):
            purple = self.purple.to_dict()
        else:
            purple = self.purple

        red: dict[str, Any] | Unset = UNSET
        if not isinstance(self.red, Unset):
            red = self.red.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if blue is not UNSET:
            field_dict["blue"] = blue
        if purple is not UNSET:
            field_dict["purple"] = purple
        if red is not UNSET:
            field_dict["red"] = red

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.season_defensive_user_progress import SeasonDefensiveUserProgress
        from ..models.season_offensive_user_progress import SeasonOffensiveUserProgress
        from ..models.season_user_progress import SeasonUserProgress

        d = dict(src_dict)
        _blue = d.pop("blue", UNSET)
        blue: SeasonDefensiveUserProgress | Unset
        if isinstance(_blue, Unset):
            blue = UNSET
        else:
            blue = SeasonDefensiveUserProgress.from_dict(_blue)

        def _parse_purple(data: object) -> None | SeasonUserProgress | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                purple_type_0 = SeasonUserProgress.from_dict(data)

                return purple_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SeasonUserProgress | Unset, data)

        purple = _parse_purple(d.pop("purple", UNSET))

        _red = d.pop("red", UNSET)
        red: SeasonOffensiveUserProgress | Unset
        if isinstance(_red, Unset):
            red = UNSET
        else:
            red = SeasonOffensiveUserProgress.from_dict(_red)

        season_user_rank_response_data = cls(
            blue=blue,
            purple=purple,
            red=red,
        )

        season_user_rank_response_data.additional_properties = d
        return season_user_rank_response_data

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
