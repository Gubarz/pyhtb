from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.user_profile_activity_fortress_type import UserProfileActivityFortressType
from ..types import UNSET, Unset

T = TypeVar("T", bound="UserProfileActivityFortress")


@_attrs_define
class UserProfileActivityFortress:
    """
    Attributes:
        type_ (UserProfileActivityFortressType):
        id (int):
        name (str):
        points (int):
        own_date (datetime.datetime):
        fortress_id (int):
        fortress_name (str):
        avatar_url (None | str | Unset):
        avatar (str | Unset):
        avatarUrl (str | Unset): Avatar URL for the activity entry.
        blood (bool | None | Unset):
    """

    type_: UserProfileActivityFortressType
    id: int
    name: str
    points: int
    own_date: datetime.datetime
    fortress_id: int
    fortress_name: str
    avatar_url: None | str | Unset = UNSET
    avatar: str | Unset = UNSET
    avatarUrl: str | Unset = UNSET
    blood: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        id = self.id

        name = self.name

        points = self.points

        own_date = self.own_date.isoformat()

        fortress_id = self.fortress_id

        fortress_name = self.fortress_name

        avatar_url: None | str | Unset
        if isinstance(self.avatar_url, Unset):
            avatar_url = UNSET
        else:
            avatar_url = self.avatar_url

        avatar = self.avatar

        avatarUrl = self.avatarUrl

        blood: bool | None | Unset
        if isinstance(self.blood, Unset):
            blood = UNSET
        else:
            blood = self.blood

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "id": id,
                "name": name,
                "points": points,
                "ownDate": own_date,
                "fortressId": fortress_id,
                "fortressName": fortress_name,
            }
        )
        if avatar_url is not UNSET:
            field_dict["avatar_url"] = avatar_url
        if avatar is not UNSET:
            field_dict["avatar"] = avatar
        if avatarUrl is not UNSET:
            field_dict["avatarUrl"] = avatarUrl
        if blood is not UNSET:
            field_dict["blood"] = blood

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = UserProfileActivityFortressType(d.pop("type"))

        id = d.pop("id")

        name = d.pop("name")

        points = d.pop("points")

        own_date = datetime.datetime.fromisoformat(d.pop("ownDate"))

        fortress_id = d.pop("fortressId")

        fortress_name = d.pop("fortressName")

        def _parse_avatar_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        avatar_url = _parse_avatar_url(d.pop("avatar_url", UNSET))

        avatar = d.pop("avatar", UNSET)

        avatarUrl = d.pop("avatarUrl", UNSET)

        def _parse_blood(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        blood = _parse_blood(d.pop("blood", UNSET))

        user_profile_activity_fortress = cls(
            type_=type_,
            id=id,
            name=name,
            points=points,
            own_date=own_date,
            fortress_id=fortress_id,
            fortress_name=fortress_name,
            avatar_url=avatar_url,
            avatar=avatar,
            avatarUrl=avatarUrl,
            blood=blood,
        )

        user_profile_activity_fortress.additional_properties = d
        return user_profile_activity_fortress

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
