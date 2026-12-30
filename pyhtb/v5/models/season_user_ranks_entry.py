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


T = TypeVar("T", bound="SeasonUserRanksEntry")


@_attrs_define
class SeasonUserRanksEntry:
    """A user's rankings and progress for a season.

    Attributes:
        background_image (str | Unset):
        blue (SeasonDefensiveUserProgress | Unset): Defensive league ranking and season progress.
        end_date (str | Unset):
        is_active (bool | Unset):
        purple (None | SeasonUserProgress | Unset):
        red (SeasonOffensiveUserProgress | Unset): Offensive league ranking and season progress.
        season_content_id (str | Unset):
        season_id (int | Unset):
        season_name (str | Unset):
        start_date (str | Unset):
    """

    background_image: str | Unset = UNSET
    blue: SeasonDefensiveUserProgress | Unset = UNSET
    end_date: str | Unset = UNSET
    is_active: bool | Unset = UNSET
    purple: None | SeasonUserProgress | Unset = UNSET
    red: SeasonOffensiveUserProgress | Unset = UNSET
    season_content_id: str | Unset = UNSET
    season_id: int | Unset = UNSET
    season_name: str | Unset = UNSET
    start_date: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.season_user_progress import SeasonUserProgress

        background_image = self.background_image

        blue: dict[str, Any] | Unset = UNSET
        if not isinstance(self.blue, Unset):
            blue = self.blue.to_dict()

        end_date = self.end_date

        is_active = self.is_active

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

        season_content_id = self.season_content_id

        season_id = self.season_id

        season_name = self.season_name

        start_date = self.start_date

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if background_image is not UNSET:
            field_dict["background_image"] = background_image
        if blue is not UNSET:
            field_dict["blue"] = blue
        if end_date is not UNSET:
            field_dict["end_date"] = end_date
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if purple is not UNSET:
            field_dict["purple"] = purple
        if red is not UNSET:
            field_dict["red"] = red
        if season_content_id is not UNSET:
            field_dict["season_content_id"] = season_content_id
        if season_id is not UNSET:
            field_dict["season_id"] = season_id
        if season_name is not UNSET:
            field_dict["season_name"] = season_name
        if start_date is not UNSET:
            field_dict["start_date"] = start_date

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.season_defensive_user_progress import SeasonDefensiveUserProgress
        from ..models.season_offensive_user_progress import SeasonOffensiveUserProgress
        from ..models.season_user_progress import SeasonUserProgress

        d = dict(src_dict)
        background_image = d.pop("background_image", UNSET)

        _blue = d.pop("blue", UNSET)
        blue: SeasonDefensiveUserProgress | Unset
        if isinstance(_blue, Unset):
            blue = UNSET
        else:
            blue = SeasonDefensiveUserProgress.from_dict(_blue)

        end_date = d.pop("end_date", UNSET)

        is_active = d.pop("is_active", UNSET)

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

        season_content_id = d.pop("season_content_id", UNSET)

        season_id = d.pop("season_id", UNSET)

        season_name = d.pop("season_name", UNSET)

        start_date = d.pop("start_date", UNSET)

        season_user_ranks_entry = cls(
            background_image=background_image,
            blue=blue,
            end_date=end_date,
            is_active=is_active,
            purple=purple,
            red=red,
            season_content_id=season_content_id,
            season_id=season_id,
            season_name=season_name,
            start_date=start_date,
        )

        season_user_ranks_entry.additional_properties = d
        return season_user_ranks_entry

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
