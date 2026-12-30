from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.public_team_members_source_response_item_team import (
        PublicTeamMembersSourceResponseItemTeam,
    )


T = TypeVar("T", bound="PublicTeamMembersSourceResponseItem")


@_attrs_define
class PublicTeamMembersSourceResponseItem:
    """
    Attributes:
        id (int | Unset):
        name (str | Unset):
        avatar (None | str | Unset):
        rank (int | Unset):
        rank_text (str | Unset):
        role (str | Unset):
        points (int | Unset):
        root_owns (int | Unset):
        user_owns (int | Unset):
        root_bloods_count (int | Unset):
        user_bloods_count (int | Unset):
        country_code (None | str | Unset):
        country_name (None | str | Unset):
        public (int | Unset):
        team (PublicTeamMembersSourceResponseItemTeam | Unset):
    """

    id: int | Unset = UNSET
    name: str | Unset = UNSET
    avatar: None | str | Unset = UNSET
    rank: int | Unset = UNSET
    rank_text: str | Unset = UNSET
    role: str | Unset = UNSET
    points: int | Unset = UNSET
    root_owns: int | Unset = UNSET
    user_owns: int | Unset = UNSET
    root_bloods_count: int | Unset = UNSET
    user_bloods_count: int | Unset = UNSET
    country_code: None | str | Unset = UNSET
    country_name: None | str | Unset = UNSET
    public: int | Unset = UNSET
    team: PublicTeamMembersSourceResponseItemTeam | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        avatar: None | str | Unset
        if isinstance(self.avatar, Unset):
            avatar = UNSET
        else:
            avatar = self.avatar

        rank = self.rank

        rank_text = self.rank_text

        role = self.role

        points = self.points

        root_owns = self.root_owns

        user_owns = self.user_owns

        root_bloods_count = self.root_bloods_count

        user_bloods_count = self.user_bloods_count

        country_code: None | str | Unset
        if isinstance(self.country_code, Unset):
            country_code = UNSET
        else:
            country_code = self.country_code

        country_name: None | str | Unset
        if isinstance(self.country_name, Unset):
            country_name = UNSET
        else:
            country_name = self.country_name

        public = self.public

        team: dict[str, Any] | Unset = UNSET
        if not isinstance(self.team, Unset):
            team = self.team.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if avatar is not UNSET:
            field_dict["avatar"] = avatar
        if rank is not UNSET:
            field_dict["rank"] = rank
        if rank_text is not UNSET:
            field_dict["rank_text"] = rank_text
        if role is not UNSET:
            field_dict["role"] = role
        if points is not UNSET:
            field_dict["points"] = points
        if root_owns is not UNSET:
            field_dict["root_owns"] = root_owns
        if user_owns is not UNSET:
            field_dict["user_owns"] = user_owns
        if root_bloods_count is not UNSET:
            field_dict["root_bloods_count"] = root_bloods_count
        if user_bloods_count is not UNSET:
            field_dict["user_bloods_count"] = user_bloods_count
        if country_code is not UNSET:
            field_dict["country_code"] = country_code
        if country_name is not UNSET:
            field_dict["country_name"] = country_name
        if public is not UNSET:
            field_dict["public"] = public
        if team is not UNSET:
            field_dict["team"] = team

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.public_team_members_source_response_item_team import (
            PublicTeamMembersSourceResponseItemTeam,
        )

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        def _parse_avatar(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        avatar = _parse_avatar(d.pop("avatar", UNSET))

        rank = d.pop("rank", UNSET)

        rank_text = d.pop("rank_text", UNSET)

        role = d.pop("role", UNSET)

        points = d.pop("points", UNSET)

        root_owns = d.pop("root_owns", UNSET)

        user_owns = d.pop("user_owns", UNSET)

        root_bloods_count = d.pop("root_bloods_count", UNSET)

        user_bloods_count = d.pop("user_bloods_count", UNSET)

        def _parse_country_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        country_code = _parse_country_code(d.pop("country_code", UNSET))

        def _parse_country_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        country_name = _parse_country_name(d.pop("country_name", UNSET))

        public = d.pop("public", UNSET)

        _team = d.pop("team", UNSET)
        team: PublicTeamMembersSourceResponseItemTeam | Unset
        if isinstance(_team, Unset):
            team = UNSET
        else:
            team = PublicTeamMembersSourceResponseItemTeam.from_dict(_team)

        public_team_members_source_response_item = cls(
            id=id,
            name=name,
            avatar=avatar,
            rank=rank,
            rank_text=rank_text,
            role=role,
            points=points,
            root_owns=root_owns,
            user_owns=user_owns,
            root_bloods_count=root_bloods_count,
            user_bloods_count=user_bloods_count,
            country_code=country_code,
            country_name=country_name,
            public=public,
            team=team,
        )

        public_team_members_source_response_item.additional_properties = d
        return public_team_members_source_response_item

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
