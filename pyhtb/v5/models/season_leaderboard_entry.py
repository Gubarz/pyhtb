from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SeasonLeaderboardEntry")


@_attrs_define
class SeasonLeaderboardEntry:
    """A season leaderboard entry.

    Attributes:
        account_id (str | Unset):
        avatar_thumb (None | str | Unset):
        bloods (Any | Unset):
        blue_league_rank (Any | Unset):
        country (None | str | Unset):
        country_name (None | str | Unset):
        flag_bloods (Any | Unset):
        flag_owns (Any | Unset):
        id (Any | Unset):
        league_rank (str | Unset):
        name (str | Unset):
        owns (Any | Unset):
        points (int | Unset):
        positive_trend (bool | Unset):
        rank (int | Unset):
        rank_trend (int | Unset):
        red_league_rank (Any | Unset):
        resource_id (int | Unset):
        root_bloods (int | Unset):
        root_owns (int | Unset):
        task_bloods (Any | Unset):
        task_owns (Any | Unset):
        user_bloods (int | Unset):
        user_owns (int | Unset):
    """

    account_id: str | Unset = UNSET
    avatar_thumb: None | str | Unset = UNSET
    bloods: Any | Unset = UNSET
    blue_league_rank: Any | Unset = UNSET
    country: None | str | Unset = UNSET
    country_name: None | str | Unset = UNSET
    flag_bloods: Any | Unset = UNSET
    flag_owns: Any | Unset = UNSET
    id: Any | Unset = UNSET
    league_rank: str | Unset = UNSET
    name: str | Unset = UNSET
    owns: Any | Unset = UNSET
    points: int | Unset = UNSET
    positive_trend: bool | Unset = UNSET
    rank: int | Unset = UNSET
    rank_trend: int | Unset = UNSET
    red_league_rank: Any | Unset = UNSET
    resource_id: int | Unset = UNSET
    root_bloods: int | Unset = UNSET
    root_owns: int | Unset = UNSET
    task_bloods: Any | Unset = UNSET
    task_owns: Any | Unset = UNSET
    user_bloods: int | Unset = UNSET
    user_owns: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_id = self.account_id

        avatar_thumb: None | str | Unset
        if isinstance(self.avatar_thumb, Unset):
            avatar_thumb = UNSET
        else:
            avatar_thumb = self.avatar_thumb

        bloods = self.bloods

        blue_league_rank = self.blue_league_rank

        country: None | str | Unset
        if isinstance(self.country, Unset):
            country = UNSET
        else:
            country = self.country

        country_name: None | str | Unset
        if isinstance(self.country_name, Unset):
            country_name = UNSET
        else:
            country_name = self.country_name

        flag_bloods = self.flag_bloods

        flag_owns = self.flag_owns

        id = self.id

        league_rank = self.league_rank

        name = self.name

        owns = self.owns

        points = self.points

        positive_trend = self.positive_trend

        rank = self.rank

        rank_trend = self.rank_trend

        red_league_rank = self.red_league_rank

        resource_id = self.resource_id

        root_bloods = self.root_bloods

        root_owns = self.root_owns

        task_bloods = self.task_bloods

        task_owns = self.task_owns

        user_bloods = self.user_bloods

        user_owns = self.user_owns

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account_id is not UNSET:
            field_dict["account_id"] = account_id
        if avatar_thumb is not UNSET:
            field_dict["avatar_thumb"] = avatar_thumb
        if bloods is not UNSET:
            field_dict["bloods"] = bloods
        if blue_league_rank is not UNSET:
            field_dict["blue_league_rank"] = blue_league_rank
        if country is not UNSET:
            field_dict["country"] = country
        if country_name is not UNSET:
            field_dict["country_name"] = country_name
        if flag_bloods is not UNSET:
            field_dict["flag_bloods"] = flag_bloods
        if flag_owns is not UNSET:
            field_dict["flag_owns"] = flag_owns
        if id is not UNSET:
            field_dict["id"] = id
        if league_rank is not UNSET:
            field_dict["league_rank"] = league_rank
        if name is not UNSET:
            field_dict["name"] = name
        if owns is not UNSET:
            field_dict["owns"] = owns
        if points is not UNSET:
            field_dict["points"] = points
        if positive_trend is not UNSET:
            field_dict["positive_trend"] = positive_trend
        if rank is not UNSET:
            field_dict["rank"] = rank
        if rank_trend is not UNSET:
            field_dict["rank_trend"] = rank_trend
        if red_league_rank is not UNSET:
            field_dict["red_league_rank"] = red_league_rank
        if resource_id is not UNSET:
            field_dict["resource_id"] = resource_id
        if root_bloods is not UNSET:
            field_dict["root_bloods"] = root_bloods
        if root_owns is not UNSET:
            field_dict["root_owns"] = root_owns
        if task_bloods is not UNSET:
            field_dict["task_bloods"] = task_bloods
        if task_owns is not UNSET:
            field_dict["task_owns"] = task_owns
        if user_bloods is not UNSET:
            field_dict["user_bloods"] = user_bloods
        if user_owns is not UNSET:
            field_dict["user_owns"] = user_owns

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        account_id = d.pop("account_id", UNSET)

        def _parse_avatar_thumb(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        avatar_thumb = _parse_avatar_thumb(d.pop("avatar_thumb", UNSET))

        bloods = d.pop("bloods", UNSET)

        blue_league_rank = d.pop("blue_league_rank", UNSET)

        def _parse_country(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        country = _parse_country(d.pop("country", UNSET))

        def _parse_country_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        country_name = _parse_country_name(d.pop("country_name", UNSET))

        flag_bloods = d.pop("flag_bloods", UNSET)

        flag_owns = d.pop("flag_owns", UNSET)

        id = d.pop("id", UNSET)

        league_rank = d.pop("league_rank", UNSET)

        name = d.pop("name", UNSET)

        owns = d.pop("owns", UNSET)

        points = d.pop("points", UNSET)

        positive_trend = d.pop("positive_trend", UNSET)

        rank = d.pop("rank", UNSET)

        rank_trend = d.pop("rank_trend", UNSET)

        red_league_rank = d.pop("red_league_rank", UNSET)

        resource_id = d.pop("resource_id", UNSET)

        root_bloods = d.pop("root_bloods", UNSET)

        root_owns = d.pop("root_owns", UNSET)

        task_bloods = d.pop("task_bloods", UNSET)

        task_owns = d.pop("task_owns", UNSET)

        user_bloods = d.pop("user_bloods", UNSET)

        user_owns = d.pop("user_owns", UNSET)

        season_leaderboard_entry = cls(
            account_id=account_id,
            avatar_thumb=avatar_thumb,
            bloods=bloods,
            blue_league_rank=blue_league_rank,
            country=country,
            country_name=country_name,
            flag_bloods=flag_bloods,
            flag_owns=flag_owns,
            id=id,
            league_rank=league_rank,
            name=name,
            owns=owns,
            points=points,
            positive_trend=positive_trend,
            rank=rank,
            rank_trend=rank_trend,
            red_league_rank=red_league_rank,
            resource_id=resource_id,
            root_bloods=root_bloods,
            root_owns=root_owns,
            task_bloods=task_bloods,
            task_owns=task_owns,
            user_bloods=user_bloods,
            user_owns=user_owns,
        )

        season_leaderboard_entry.additional_properties = d
        return season_leaderboard_entry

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
