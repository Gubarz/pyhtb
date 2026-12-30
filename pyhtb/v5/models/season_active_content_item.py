from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.season_active_content_item_user_bloods_item import (
        SeasonActiveContentItemUserBloodsItem,
    )


T = TypeVar("T", bound="SeasonActiveContentItem")


@_attrs_define
class SeasonActiveContentItem:
    """Active offensive seasonal content.

    Attributes:
        completion_points (int | Unset):
        is_active (bool | Unset):
        is_rated (bool | Unset):
        auth_user_has_root_blood (bool | Unset):
        auth_user_has_user_blood (bool | Unset):
        auth_user_number_of_flags (int | Unset):
        avatar (str | Unset):
        blood_points (Any | Unset):
        category (Any | Unset):
        content_id (str | Unset):
        difficulty_text (str | Unset):
        id (int | Unset):
        is_owned (Any | Unset):
        is_owned_root (bool | Unset):
        is_owned_user (bool | Unset):
        is_released (bool | Unset):
        name (str | Unset):
        number_of_flags (int | Unset):
        os (str | Unset):
        rating (float | Unset):
        rating_count (int | Unset):
        release_time (str | Unset):
        root_blood_points (int | Unset):
        root_own_points (int | Unset):
        total_points (int | Unset):
        type_ (str | Unset):
        user_blood_points (int | Unset):
        user_bloods (list[SeasonActiveContentItemUserBloodsItem] | Unset):
        user_own_points (int | Unset):
    """

    completion_points: int | Unset = UNSET
    is_active: bool | Unset = UNSET
    is_rated: bool | Unset = UNSET
    auth_user_has_root_blood: bool | Unset = UNSET
    auth_user_has_user_blood: bool | Unset = UNSET
    auth_user_number_of_flags: int | Unset = UNSET
    avatar: str | Unset = UNSET
    blood_points: Any | Unset = UNSET
    category: Any | Unset = UNSET
    content_id: str | Unset = UNSET
    difficulty_text: str | Unset = UNSET
    id: int | Unset = UNSET
    is_owned: Any | Unset = UNSET
    is_owned_root: bool | Unset = UNSET
    is_owned_user: bool | Unset = UNSET
    is_released: bool | Unset = UNSET
    name: str | Unset = UNSET
    number_of_flags: int | Unset = UNSET
    os: str | Unset = UNSET
    rating: float | Unset = UNSET
    rating_count: int | Unset = UNSET
    release_time: str | Unset = UNSET
    root_blood_points: int | Unset = UNSET
    root_own_points: int | Unset = UNSET
    total_points: int | Unset = UNSET
    type_: str | Unset = UNSET
    user_blood_points: int | Unset = UNSET
    user_bloods: list[SeasonActiveContentItemUserBloodsItem] | Unset = UNSET
    user_own_points: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        completion_points = self.completion_points

        is_active = self.is_active

        is_rated = self.is_rated

        auth_user_has_root_blood = self.auth_user_has_root_blood

        auth_user_has_user_blood = self.auth_user_has_user_blood

        auth_user_number_of_flags = self.auth_user_number_of_flags

        avatar = self.avatar

        blood_points = self.blood_points

        category = self.category

        content_id = self.content_id

        difficulty_text = self.difficulty_text

        id = self.id

        is_owned = self.is_owned

        is_owned_root = self.is_owned_root

        is_owned_user = self.is_owned_user

        is_released = self.is_released

        name = self.name

        number_of_flags = self.number_of_flags

        os = self.os

        rating = self.rating

        rating_count = self.rating_count

        release_time = self.release_time

        root_blood_points = self.root_blood_points

        root_own_points = self.root_own_points

        total_points = self.total_points

        type_ = self.type_

        user_blood_points = self.user_blood_points

        user_bloods: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.user_bloods, Unset):
            user_bloods = []
            for user_bloods_item_data in self.user_bloods:
                user_bloods_item = user_bloods_item_data.to_dict()
                user_bloods.append(user_bloods_item)

        user_own_points = self.user_own_points

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if completion_points is not UNSET:
            field_dict["completion_points"] = completion_points
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if is_rated is not UNSET:
            field_dict["is_rated"] = is_rated
        if auth_user_has_root_blood is not UNSET:
            field_dict["auth_user_has_root_blood"] = auth_user_has_root_blood
        if auth_user_has_user_blood is not UNSET:
            field_dict["auth_user_has_user_blood"] = auth_user_has_user_blood
        if auth_user_number_of_flags is not UNSET:
            field_dict["auth_user_number_of_flags"] = auth_user_number_of_flags
        if avatar is not UNSET:
            field_dict["avatar"] = avatar
        if blood_points is not UNSET:
            field_dict["blood_points"] = blood_points
        if category is not UNSET:
            field_dict["category"] = category
        if content_id is not UNSET:
            field_dict["content_id"] = content_id
        if difficulty_text is not UNSET:
            field_dict["difficulty_text"] = difficulty_text
        if id is not UNSET:
            field_dict["id"] = id
        if is_owned is not UNSET:
            field_dict["is_owned"] = is_owned
        if is_owned_root is not UNSET:
            field_dict["is_owned_root"] = is_owned_root
        if is_owned_user is not UNSET:
            field_dict["is_owned_user"] = is_owned_user
        if is_released is not UNSET:
            field_dict["is_released"] = is_released
        if name is not UNSET:
            field_dict["name"] = name
        if number_of_flags is not UNSET:
            field_dict["number_of_flags"] = number_of_flags
        if os is not UNSET:
            field_dict["os"] = os
        if rating is not UNSET:
            field_dict["rating"] = rating
        if rating_count is not UNSET:
            field_dict["rating_count"] = rating_count
        if release_time is not UNSET:
            field_dict["release_time"] = release_time
        if root_blood_points is not UNSET:
            field_dict["root_blood_points"] = root_blood_points
        if root_own_points is not UNSET:
            field_dict["root_own_points"] = root_own_points
        if total_points is not UNSET:
            field_dict["total_points"] = total_points
        if type_ is not UNSET:
            field_dict["type"] = type_
        if user_blood_points is not UNSET:
            field_dict["user_blood_points"] = user_blood_points
        if user_bloods is not UNSET:
            field_dict["user_bloods"] = user_bloods
        if user_own_points is not UNSET:
            field_dict["user_own_points"] = user_own_points

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.season_active_content_item_user_bloods_item import (
            SeasonActiveContentItemUserBloodsItem,
        )

        d = dict(src_dict)
        completion_points = d.pop("completion_points", UNSET)

        is_active = d.pop("is_active", UNSET)

        is_rated = d.pop("is_rated", UNSET)

        auth_user_has_root_blood = d.pop("auth_user_has_root_blood", UNSET)

        auth_user_has_user_blood = d.pop("auth_user_has_user_blood", UNSET)

        auth_user_number_of_flags = d.pop("auth_user_number_of_flags", UNSET)

        avatar = d.pop("avatar", UNSET)

        blood_points = d.pop("blood_points", UNSET)

        category = d.pop("category", UNSET)

        content_id = d.pop("content_id", UNSET)

        difficulty_text = d.pop("difficulty_text", UNSET)

        id = d.pop("id", UNSET)

        is_owned = d.pop("is_owned", UNSET)

        is_owned_root = d.pop("is_owned_root", UNSET)

        is_owned_user = d.pop("is_owned_user", UNSET)

        is_released = d.pop("is_released", UNSET)

        name = d.pop("name", UNSET)

        number_of_flags = d.pop("number_of_flags", UNSET)

        os = d.pop("os", UNSET)

        rating = d.pop("rating", UNSET)

        rating_count = d.pop("rating_count", UNSET)

        release_time = d.pop("release_time", UNSET)

        root_blood_points = d.pop("root_blood_points", UNSET)

        root_own_points = d.pop("root_own_points", UNSET)

        total_points = d.pop("total_points", UNSET)

        type_ = d.pop("type", UNSET)

        user_blood_points = d.pop("user_blood_points", UNSET)

        _user_bloods = d.pop("user_bloods", UNSET)
        user_bloods: list[SeasonActiveContentItemUserBloodsItem] | Unset = UNSET
        if _user_bloods is not UNSET:
            user_bloods = []
            for user_bloods_item_data in _user_bloods:
                user_bloods_item = SeasonActiveContentItemUserBloodsItem.from_dict(
                    user_bloods_item_data
                )

                user_bloods.append(user_bloods_item)

        user_own_points = d.pop("user_own_points", UNSET)

        season_active_content_item = cls(
            completion_points=completion_points,
            is_active=is_active,
            is_rated=is_rated,
            auth_user_has_root_blood=auth_user_has_root_blood,
            auth_user_has_user_blood=auth_user_has_user_blood,
            auth_user_number_of_flags=auth_user_number_of_flags,
            avatar=avatar,
            blood_points=blood_points,
            category=category,
            content_id=content_id,
            difficulty_text=difficulty_text,
            id=id,
            is_owned=is_owned,
            is_owned_root=is_owned_root,
            is_owned_user=is_owned_user,
            is_released=is_released,
            name=name,
            number_of_flags=number_of_flags,
            os=os,
            rating=rating,
            rating_count=rating_count,
            release_time=release_time,
            root_blood_points=root_blood_points,
            root_own_points=root_own_points,
            total_points=total_points,
            type_=type_,
            user_blood_points=user_blood_points,
            user_bloods=user_bloods,
            user_own_points=user_own_points,
        )

        season_active_content_item.additional_properties = d
        return season_active_content_item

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
