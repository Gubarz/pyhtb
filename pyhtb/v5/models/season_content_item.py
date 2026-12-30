from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SeasonContentItem")


@_attrs_define
class SeasonContentItem:
    """Offensive seasonal content.

    Attributes:
        category (Any | Unset):
        active (bool | Unset):
        auth_user_has_blood (Any | Unset):
        auth_user_number_of_flags (Any | Unset):
        avatar (str | Unset):
        blood_points (Any | Unset):
        content_id (str | Unset):
        difficulty_text (str | Unset):
        id (int | Unset):
        is_owned (Any | Unset):
        is_owned_root (bool | Unset):
        is_owned_user (bool | Unset):
        is_released (bool | Unset):
        is_root_blood (bool | Unset):
        is_user_blood (bool | Unset):
        name (str | Unset):
        number_of_flags (Any | Unset):
        os (str | Unset):
        rating (float | Unset):
        ratingCount (Any | Unset):
        rating_count (int | Unset):
        release_time (str | Unset):
        root_blood_points (int | Unset):
        root_points (int | Unset):
        total_points (Any | Unset):
        type_ (str | Unset):
        unknown (bool | Unset):
        user_blood_points (int | Unset):
        user_points (int | Unset):
    """

    category: Any | Unset = UNSET
    active: bool | Unset = UNSET
    auth_user_has_blood: Any | Unset = UNSET
    auth_user_number_of_flags: Any | Unset = UNSET
    avatar: str | Unset = UNSET
    blood_points: Any | Unset = UNSET
    content_id: str | Unset = UNSET
    difficulty_text: str | Unset = UNSET
    id: int | Unset = UNSET
    is_owned: Any | Unset = UNSET
    is_owned_root: bool | Unset = UNSET
    is_owned_user: bool | Unset = UNSET
    is_released: bool | Unset = UNSET
    is_root_blood: bool | Unset = UNSET
    is_user_blood: bool | Unset = UNSET
    name: str | Unset = UNSET
    number_of_flags: Any | Unset = UNSET
    os: str | Unset = UNSET
    rating: float | Unset = UNSET
    ratingCount: Any | Unset = UNSET
    rating_count: int | Unset = UNSET
    release_time: str | Unset = UNSET
    root_blood_points: int | Unset = UNSET
    root_points: int | Unset = UNSET
    total_points: Any | Unset = UNSET
    type_: str | Unset = UNSET
    unknown: bool | Unset = UNSET
    user_blood_points: int | Unset = UNSET
    user_points: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        category = self.category

        active = self.active

        auth_user_has_blood = self.auth_user_has_blood

        auth_user_number_of_flags = self.auth_user_number_of_flags

        avatar = self.avatar

        blood_points = self.blood_points

        content_id = self.content_id

        difficulty_text = self.difficulty_text

        id = self.id

        is_owned = self.is_owned

        is_owned_root = self.is_owned_root

        is_owned_user = self.is_owned_user

        is_released = self.is_released

        is_root_blood = self.is_root_blood

        is_user_blood = self.is_user_blood

        name = self.name

        number_of_flags = self.number_of_flags

        os = self.os

        rating = self.rating

        ratingCount = self.ratingCount

        rating_count = self.rating_count

        release_time = self.release_time

        root_blood_points = self.root_blood_points

        root_points = self.root_points

        total_points = self.total_points

        type_ = self.type_

        unknown = self.unknown

        user_blood_points = self.user_blood_points

        user_points = self.user_points

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if category is not UNSET:
            field_dict["category"] = category
        if active is not UNSET:
            field_dict["active"] = active
        if auth_user_has_blood is not UNSET:
            field_dict["auth_user_has_blood"] = auth_user_has_blood
        if auth_user_number_of_flags is not UNSET:
            field_dict["auth_user_number_of_flags"] = auth_user_number_of_flags
        if avatar is not UNSET:
            field_dict["avatar"] = avatar
        if blood_points is not UNSET:
            field_dict["blood_points"] = blood_points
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
        if is_root_blood is not UNSET:
            field_dict["is_root_blood"] = is_root_blood
        if is_user_blood is not UNSET:
            field_dict["is_user_blood"] = is_user_blood
        if name is not UNSET:
            field_dict["name"] = name
        if number_of_flags is not UNSET:
            field_dict["number_of_flags"] = number_of_flags
        if os is not UNSET:
            field_dict["os"] = os
        if rating is not UNSET:
            field_dict["rating"] = rating
        if ratingCount is not UNSET:
            field_dict["ratingCount"] = ratingCount
        if rating_count is not UNSET:
            field_dict["rating_count"] = rating_count
        if release_time is not UNSET:
            field_dict["release_time"] = release_time
        if root_blood_points is not UNSET:
            field_dict["root_blood_points"] = root_blood_points
        if root_points is not UNSET:
            field_dict["root_points"] = root_points
        if total_points is not UNSET:
            field_dict["total_points"] = total_points
        if type_ is not UNSET:
            field_dict["type"] = type_
        if unknown is not UNSET:
            field_dict["unknown"] = unknown
        if user_blood_points is not UNSET:
            field_dict["user_blood_points"] = user_blood_points
        if user_points is not UNSET:
            field_dict["user_points"] = user_points

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        category = d.pop("category", UNSET)

        active = d.pop("active", UNSET)

        auth_user_has_blood = d.pop("auth_user_has_blood", UNSET)

        auth_user_number_of_flags = d.pop("auth_user_number_of_flags", UNSET)

        avatar = d.pop("avatar", UNSET)

        blood_points = d.pop("blood_points", UNSET)

        content_id = d.pop("content_id", UNSET)

        difficulty_text = d.pop("difficulty_text", UNSET)

        id = d.pop("id", UNSET)

        is_owned = d.pop("is_owned", UNSET)

        is_owned_root = d.pop("is_owned_root", UNSET)

        is_owned_user = d.pop("is_owned_user", UNSET)

        is_released = d.pop("is_released", UNSET)

        is_root_blood = d.pop("is_root_blood", UNSET)

        is_user_blood = d.pop("is_user_blood", UNSET)

        name = d.pop("name", UNSET)

        number_of_flags = d.pop("number_of_flags", UNSET)

        os = d.pop("os", UNSET)

        rating = d.pop("rating", UNSET)

        ratingCount = d.pop("ratingCount", UNSET)

        rating_count = d.pop("rating_count", UNSET)

        release_time = d.pop("release_time", UNSET)

        root_blood_points = d.pop("root_blood_points", UNSET)

        root_points = d.pop("root_points", UNSET)

        total_points = d.pop("total_points", UNSET)

        type_ = d.pop("type", UNSET)

        unknown = d.pop("unknown", UNSET)

        user_blood_points = d.pop("user_blood_points", UNSET)

        user_points = d.pop("user_points", UNSET)

        season_content_item = cls(
            category=category,
            active=active,
            auth_user_has_blood=auth_user_has_blood,
            auth_user_number_of_flags=auth_user_number_of_flags,
            avatar=avatar,
            blood_points=blood_points,
            content_id=content_id,
            difficulty_text=difficulty_text,
            id=id,
            is_owned=is_owned,
            is_owned_root=is_owned_root,
            is_owned_user=is_owned_user,
            is_released=is_released,
            is_root_blood=is_root_blood,
            is_user_blood=is_user_blood,
            name=name,
            number_of_flags=number_of_flags,
            os=os,
            rating=rating,
            ratingCount=ratingCount,
            rating_count=rating_count,
            release_time=release_time,
            root_blood_points=root_blood_points,
            root_points=root_points,
            total_points=total_points,
            type_=type_,
            unknown=unknown,
            user_blood_points=user_blood_points,
            user_points=user_points,
        )

        season_content_item.additional_properties = d
        return season_content_item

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
