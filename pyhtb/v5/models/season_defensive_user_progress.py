from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.season_defensive_user_progress_total_season_flags import (
        SeasonDefensiveUserProgressTotalSeasonFlags,
    )
    from ..models.season_progress_count import SeasonProgressCount


T = TypeVar("T", bound="SeasonDefensiveUserProgress")


@_attrs_define
class SeasonDefensiveUserProgress:
    """Defensive league ranking and season progress.

    Attributes:
        total_season_sherlocks (SeasonProgressCount | Unset): Completed and total counts.
        flags_to_next_rank (SeasonProgressCount | Unset): Completed and total counts.
        league (Any | None | Unset):
        rank (Any | None | Unset):
        total_season_bloods (int | Unset):
        total_season_flags (SeasonDefensiveUserProgressTotalSeasonFlags | Unset):
        total_season_points (int | Unset):
        total_season_tasks (SeasonProgressCount | Unset): Completed and total counts.
    """

    total_season_sherlocks: SeasonProgressCount | Unset = UNSET
    flags_to_next_rank: SeasonProgressCount | Unset = UNSET
    league: Any | None | Unset = UNSET
    rank: Any | None | Unset = UNSET
    total_season_bloods: int | Unset = UNSET
    total_season_flags: SeasonDefensiveUserProgressTotalSeasonFlags | Unset = UNSET
    total_season_points: int | Unset = UNSET
    total_season_tasks: SeasonProgressCount | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        total_season_sherlocks: dict[str, Any] | Unset = UNSET
        if not isinstance(self.total_season_sherlocks, Unset):
            total_season_sherlocks = self.total_season_sherlocks.to_dict()

        flags_to_next_rank: dict[str, Any] | Unset = UNSET
        if not isinstance(self.flags_to_next_rank, Unset):
            flags_to_next_rank = self.flags_to_next_rank.to_dict()

        league: Any | None | Unset
        if isinstance(self.league, Unset):
            league = UNSET
        else:
            league = self.league

        rank: Any | None | Unset
        if isinstance(self.rank, Unset):
            rank = UNSET
        else:
            rank = self.rank

        total_season_bloods = self.total_season_bloods

        total_season_flags: dict[str, Any] | Unset = UNSET
        if not isinstance(self.total_season_flags, Unset):
            total_season_flags = self.total_season_flags.to_dict()

        total_season_points = self.total_season_points

        total_season_tasks: dict[str, Any] | Unset = UNSET
        if not isinstance(self.total_season_tasks, Unset):
            total_season_tasks = self.total_season_tasks.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if total_season_sherlocks is not UNSET:
            field_dict["total_season_sherlocks"] = total_season_sherlocks
        if flags_to_next_rank is not UNSET:
            field_dict["flags_to_next_rank"] = flags_to_next_rank
        if league is not UNSET:
            field_dict["league"] = league
        if rank is not UNSET:
            field_dict["rank"] = rank
        if total_season_bloods is not UNSET:
            field_dict["total_season_bloods"] = total_season_bloods
        if total_season_flags is not UNSET:
            field_dict["total_season_flags"] = total_season_flags
        if total_season_points is not UNSET:
            field_dict["total_season_points"] = total_season_points
        if total_season_tasks is not UNSET:
            field_dict["total_season_tasks"] = total_season_tasks

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.season_defensive_user_progress_total_season_flags import (
            SeasonDefensiveUserProgressTotalSeasonFlags,
        )
        from ..models.season_progress_count import SeasonProgressCount

        d = dict(src_dict)
        _total_season_sherlocks = d.pop("total_season_sherlocks", UNSET)
        total_season_sherlocks: SeasonProgressCount | Unset
        if isinstance(_total_season_sherlocks, Unset):
            total_season_sherlocks = UNSET
        else:
            total_season_sherlocks = SeasonProgressCount.from_dict(
                _total_season_sherlocks
            )

        _flags_to_next_rank = d.pop("flags_to_next_rank", UNSET)
        flags_to_next_rank: SeasonProgressCount | Unset
        if isinstance(_flags_to_next_rank, Unset):
            flags_to_next_rank = UNSET
        else:
            flags_to_next_rank = SeasonProgressCount.from_dict(_flags_to_next_rank)

        def _parse_league(data: object) -> Any | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Any | None | Unset, data)

        league = _parse_league(d.pop("league", UNSET))

        def _parse_rank(data: object) -> Any | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Any | None | Unset, data)

        rank = _parse_rank(d.pop("rank", UNSET))

        total_season_bloods = d.pop("total_season_bloods", UNSET)

        _total_season_flags = d.pop("total_season_flags", UNSET)
        total_season_flags: SeasonDefensiveUserProgressTotalSeasonFlags | Unset
        if isinstance(_total_season_flags, Unset):
            total_season_flags = UNSET
        else:
            total_season_flags = SeasonDefensiveUserProgressTotalSeasonFlags.from_dict(
                _total_season_flags
            )

        total_season_points = d.pop("total_season_points", UNSET)

        _total_season_tasks = d.pop("total_season_tasks", UNSET)
        total_season_tasks: SeasonProgressCount | Unset
        if isinstance(_total_season_tasks, Unset):
            total_season_tasks = UNSET
        else:
            total_season_tasks = SeasonProgressCount.from_dict(_total_season_tasks)

        season_defensive_user_progress = cls(
            total_season_sherlocks=total_season_sherlocks,
            flags_to_next_rank=flags_to_next_rank,
            league=league,
            rank=rank,
            total_season_bloods=total_season_bloods,
            total_season_flags=total_season_flags,
            total_season_points=total_season_points,
            total_season_tasks=total_season_tasks,
        )

        season_defensive_user_progress.additional_properties = d
        return season_defensive_user_progress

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
