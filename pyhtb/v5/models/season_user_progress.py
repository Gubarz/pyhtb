from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.season_user_progress_flags_to_next_rank import (
        SeasonUserProgressFlagsToNextRank,
    )
    from ..models.season_user_progress_total_season_flags import (
        SeasonUserProgressTotalSeasonFlags,
    )
    from ..models.season_user_progress_total_season_tasks import (
        SeasonUserProgressTotalSeasonTasks,
    )


T = TypeVar("T", bound="SeasonUserProgress")


@_attrs_define
class SeasonUserProgress:
    """Combined league ranking and season progress.

    Attributes:
        rank (Any | Unset):
        league (Any | Unset):
        total_season_points (Any | Unset):
        total_season_bloods (Any | Unset):
        flags_to_next_rank (SeasonUserProgressFlagsToNextRank | Unset):
        total_season_flags (SeasonUserProgressTotalSeasonFlags | Unset):
        total_season_tasks (SeasonUserProgressTotalSeasonTasks | Unset):
    """

    rank: Any | Unset = UNSET
    league: Any | Unset = UNSET
    total_season_points: Any | Unset = UNSET
    total_season_bloods: Any | Unset = UNSET
    flags_to_next_rank: SeasonUserProgressFlagsToNextRank | Unset = UNSET
    total_season_flags: SeasonUserProgressTotalSeasonFlags | Unset = UNSET
    total_season_tasks: SeasonUserProgressTotalSeasonTasks | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rank = self.rank

        league = self.league

        total_season_points = self.total_season_points

        total_season_bloods = self.total_season_bloods

        flags_to_next_rank: dict[str, Any] | Unset = UNSET
        if not isinstance(self.flags_to_next_rank, Unset):
            flags_to_next_rank = self.flags_to_next_rank.to_dict()

        total_season_flags: dict[str, Any] | Unset = UNSET
        if not isinstance(self.total_season_flags, Unset):
            total_season_flags = self.total_season_flags.to_dict()

        total_season_tasks: dict[str, Any] | Unset = UNSET
        if not isinstance(self.total_season_tasks, Unset):
            total_season_tasks = self.total_season_tasks.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if rank is not UNSET:
            field_dict["rank"] = rank
        if league is not UNSET:
            field_dict["league"] = league
        if total_season_points is not UNSET:
            field_dict["total_season_points"] = total_season_points
        if total_season_bloods is not UNSET:
            field_dict["total_season_bloods"] = total_season_bloods
        if flags_to_next_rank is not UNSET:
            field_dict["flags_to_next_rank"] = flags_to_next_rank
        if total_season_flags is not UNSET:
            field_dict["total_season_flags"] = total_season_flags
        if total_season_tasks is not UNSET:
            field_dict["total_season_tasks"] = total_season_tasks

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.season_user_progress_flags_to_next_rank import (
            SeasonUserProgressFlagsToNextRank,
        )
        from ..models.season_user_progress_total_season_flags import (
            SeasonUserProgressTotalSeasonFlags,
        )
        from ..models.season_user_progress_total_season_tasks import (
            SeasonUserProgressTotalSeasonTasks,
        )

        d = dict(src_dict)
        rank = d.pop("rank", UNSET)

        league = d.pop("league", UNSET)

        total_season_points = d.pop("total_season_points", UNSET)

        total_season_bloods = d.pop("total_season_bloods", UNSET)

        _flags_to_next_rank = d.pop("flags_to_next_rank", UNSET)
        flags_to_next_rank: SeasonUserProgressFlagsToNextRank | Unset
        if isinstance(_flags_to_next_rank, Unset):
            flags_to_next_rank = UNSET
        else:
            flags_to_next_rank = SeasonUserProgressFlagsToNextRank.from_dict(
                _flags_to_next_rank
            )

        _total_season_flags = d.pop("total_season_flags", UNSET)
        total_season_flags: SeasonUserProgressTotalSeasonFlags | Unset
        if isinstance(_total_season_flags, Unset):
            total_season_flags = UNSET
        else:
            total_season_flags = SeasonUserProgressTotalSeasonFlags.from_dict(
                _total_season_flags
            )

        _total_season_tasks = d.pop("total_season_tasks", UNSET)
        total_season_tasks: SeasonUserProgressTotalSeasonTasks | Unset
        if isinstance(_total_season_tasks, Unset):
            total_season_tasks = UNSET
        else:
            total_season_tasks = SeasonUserProgressTotalSeasonTasks.from_dict(
                _total_season_tasks
            )

        season_user_progress = cls(
            rank=rank,
            league=league,
            total_season_points=total_season_points,
            total_season_bloods=total_season_bloods,
            flags_to_next_rank=flags_to_next_rank,
            total_season_flags=total_season_flags,
            total_season_tasks=total_season_tasks,
        )

        season_user_progress.additional_properties = d
        return season_user_progress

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
