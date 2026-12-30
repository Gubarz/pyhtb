from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.user_profile_activity_challenge_type import (
    UserProfileActivityChallengeType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="UserProfileActivityChallenge")


@_attrs_define
class UserProfileActivityChallenge:
    """
    Attributes:
        type_ (UserProfileActivityChallengeType):
        id (int):
        name (str):
        points (int):
        own_date (datetime.datetime):
        blood (bool):
        category_name (str):
        avatar_url (None | str | Unset):
        avatar (str | Unset):
        avatarUrl (str | Unset): Avatar URL for the activity entry.
    """

    type_: UserProfileActivityChallengeType
    id: int
    name: str
    points: int
    own_date: datetime.datetime
    blood: bool
    category_name: str
    avatar_url: None | str | Unset = UNSET
    avatar: str | Unset = UNSET
    avatarUrl: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        id = self.id

        name = self.name

        points = self.points

        own_date = self.own_date.isoformat()

        blood = self.blood

        category_name = self.category_name

        avatar_url: None | str | Unset
        if isinstance(self.avatar_url, Unset):
            avatar_url = UNSET
        else:
            avatar_url = self.avatar_url

        avatar = self.avatar

        avatarUrl = self.avatarUrl

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "id": id,
                "name": name,
                "points": points,
                "ownDate": own_date,
                "blood": blood,
                "categoryName": category_name,
            }
        )
        if avatar_url is not UNSET:
            field_dict["avatar_url"] = avatar_url
        if avatar is not UNSET:
            field_dict["avatar"] = avatar
        if avatarUrl is not UNSET:
            field_dict["avatarUrl"] = avatarUrl

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = UserProfileActivityChallengeType(d.pop("type"))

        id = d.pop("id")

        name = d.pop("name")

        points = d.pop("points")

        own_date = datetime.datetime.fromisoformat(d.pop("ownDate"))

        blood = d.pop("blood")

        category_name = d.pop("categoryName")

        def _parse_avatar_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        avatar_url = _parse_avatar_url(d.pop("avatar_url", UNSET))

        avatar = d.pop("avatar", UNSET)

        avatarUrl = d.pop("avatarUrl", UNSET)

        user_profile_activity_challenge = cls(
            type_=type_,
            id=id,
            name=name,
            points=points,
            own_date=own_date,
            blood=blood,
            category_name=category_name,
            avatar_url=avatar_url,
            avatar=avatar,
            avatarUrl=avatarUrl,
        )

        user_profile_activity_challenge.additional_properties = d
        return user_profile_activity_challenge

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
