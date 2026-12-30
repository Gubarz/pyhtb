from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SeasonDefensiveContentItem")


@_attrs_define
class SeasonDefensiveContentItem:
    """Defensive seasonal content.

    Attributes:
        category (Any | Unset):
        id (Any | Unset):
        name (Any | Unset):
        avatar (Any | Unset):
        os (Any | Unset):
        difficulty_text (Any | Unset):
        release_time (Any | Unset):
        active (Any | Unset):
        is_released (Any | Unset):
        unknown (Any | Unset):
        is_owned (Any | Unset):
        is_owned_user (Any | Unset):
        is_owned_root (Any | Unset):
        is_user_blood (Any | Unset):
        is_root_blood (Any | Unset):
        user_points (Any | Unset):
        root_points (Any | Unset):
        user_blood_points (Any | Unset):
        root_blood_points (Any | Unset):
        auth_user_number_of_flags (Any | Unset):
        number_of_flags (Any | Unset):
        auth_user_has_blood (Any | Unset):
        blood_points (Any | Unset):
        total_points (Any | Unset):
        rating (Any | Unset):
        ratingCount (Any | Unset):
        rating_count (int | None | Unset):
    """

    category: Any | Unset = UNSET
    id: Any | Unset = UNSET
    name: Any | Unset = UNSET
    avatar: Any | Unset = UNSET
    os: Any | Unset = UNSET
    difficulty_text: Any | Unset = UNSET
    release_time: Any | Unset = UNSET
    active: Any | Unset = UNSET
    is_released: Any | Unset = UNSET
    unknown: Any | Unset = UNSET
    is_owned: Any | Unset = UNSET
    is_owned_user: Any | Unset = UNSET
    is_owned_root: Any | Unset = UNSET
    is_user_blood: Any | Unset = UNSET
    is_root_blood: Any | Unset = UNSET
    user_points: Any | Unset = UNSET
    root_points: Any | Unset = UNSET
    user_blood_points: Any | Unset = UNSET
    root_blood_points: Any | Unset = UNSET
    auth_user_number_of_flags: Any | Unset = UNSET
    number_of_flags: Any | Unset = UNSET
    auth_user_has_blood: Any | Unset = UNSET
    blood_points: Any | Unset = UNSET
    total_points: Any | Unset = UNSET
    rating: Any | Unset = UNSET
    ratingCount: Any | Unset = UNSET
    rating_count: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        category = self.category

        id = self.id

        name = self.name

        avatar = self.avatar

        os = self.os

        difficulty_text = self.difficulty_text

        release_time = self.release_time

        active = self.active

        is_released = self.is_released

        unknown = self.unknown

        is_owned = self.is_owned

        is_owned_user = self.is_owned_user

        is_owned_root = self.is_owned_root

        is_user_blood = self.is_user_blood

        is_root_blood = self.is_root_blood

        user_points = self.user_points

        root_points = self.root_points

        user_blood_points = self.user_blood_points

        root_blood_points = self.root_blood_points

        auth_user_number_of_flags = self.auth_user_number_of_flags

        number_of_flags = self.number_of_flags

        auth_user_has_blood = self.auth_user_has_blood

        blood_points = self.blood_points

        total_points = self.total_points

        rating = self.rating

        ratingCount = self.ratingCount

        rating_count: int | None | Unset
        if isinstance(self.rating_count, Unset):
            rating_count = UNSET
        else:
            rating_count = self.rating_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if category is not UNSET:
            field_dict["category"] = category
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if avatar is not UNSET:
            field_dict["avatar"] = avatar
        if os is not UNSET:
            field_dict["os"] = os
        if difficulty_text is not UNSET:
            field_dict["difficulty_text"] = difficulty_text
        if release_time is not UNSET:
            field_dict["release_time"] = release_time
        if active is not UNSET:
            field_dict["active"] = active
        if is_released is not UNSET:
            field_dict["is_released"] = is_released
        if unknown is not UNSET:
            field_dict["unknown"] = unknown
        if is_owned is not UNSET:
            field_dict["is_owned"] = is_owned
        if is_owned_user is not UNSET:
            field_dict["is_owned_user"] = is_owned_user
        if is_owned_root is not UNSET:
            field_dict["is_owned_root"] = is_owned_root
        if is_user_blood is not UNSET:
            field_dict["is_user_blood"] = is_user_blood
        if is_root_blood is not UNSET:
            field_dict["is_root_blood"] = is_root_blood
        if user_points is not UNSET:
            field_dict["user_points"] = user_points
        if root_points is not UNSET:
            field_dict["root_points"] = root_points
        if user_blood_points is not UNSET:
            field_dict["user_blood_points"] = user_blood_points
        if root_blood_points is not UNSET:
            field_dict["root_blood_points"] = root_blood_points
        if auth_user_number_of_flags is not UNSET:
            field_dict["auth_user_number_of_flags"] = auth_user_number_of_flags
        if number_of_flags is not UNSET:
            field_dict["number_of_flags"] = number_of_flags
        if auth_user_has_blood is not UNSET:
            field_dict["auth_user_has_blood"] = auth_user_has_blood
        if blood_points is not UNSET:
            field_dict["blood_points"] = blood_points
        if total_points is not UNSET:
            field_dict["total_points"] = total_points
        if rating is not UNSET:
            field_dict["rating"] = rating
        if ratingCount is not UNSET:
            field_dict["ratingCount"] = ratingCount
        if rating_count is not UNSET:
            field_dict["rating_count"] = rating_count

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        category = d.pop("category", UNSET)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        avatar = d.pop("avatar", UNSET)

        os = d.pop("os", UNSET)

        difficulty_text = d.pop("difficulty_text", UNSET)

        release_time = d.pop("release_time", UNSET)

        active = d.pop("active", UNSET)

        is_released = d.pop("is_released", UNSET)

        unknown = d.pop("unknown", UNSET)

        is_owned = d.pop("is_owned", UNSET)

        is_owned_user = d.pop("is_owned_user", UNSET)

        is_owned_root = d.pop("is_owned_root", UNSET)

        is_user_blood = d.pop("is_user_blood", UNSET)

        is_root_blood = d.pop("is_root_blood", UNSET)

        user_points = d.pop("user_points", UNSET)

        root_points = d.pop("root_points", UNSET)

        user_blood_points = d.pop("user_blood_points", UNSET)

        root_blood_points = d.pop("root_blood_points", UNSET)

        auth_user_number_of_flags = d.pop("auth_user_number_of_flags", UNSET)

        number_of_flags = d.pop("number_of_flags", UNSET)

        auth_user_has_blood = d.pop("auth_user_has_blood", UNSET)

        blood_points = d.pop("blood_points", UNSET)

        total_points = d.pop("total_points", UNSET)

        rating = d.pop("rating", UNSET)

        ratingCount = d.pop("ratingCount", UNSET)

        def _parse_rating_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        rating_count = _parse_rating_count(d.pop("rating_count", UNSET))

        season_defensive_content_item = cls(
            category=category,
            id=id,
            name=name,
            avatar=avatar,
            os=os,
            difficulty_text=difficulty_text,
            release_time=release_time,
            active=active,
            is_released=is_released,
            unknown=unknown,
            is_owned=is_owned,
            is_owned_user=is_owned_user,
            is_owned_root=is_owned_root,
            is_user_blood=is_user_blood,
            is_root_blood=is_root_blood,
            user_points=user_points,
            root_points=root_points,
            user_blood_points=user_blood_points,
            root_blood_points=root_blood_points,
            auth_user_number_of_flags=auth_user_number_of_flags,
            number_of_flags=number_of_flags,
            auth_user_has_blood=auth_user_has_blood,
            blood_points=blood_points,
            total_points=total_points,
            rating=rating,
            ratingCount=ratingCount,
            rating_count=rating_count,
        )

        season_defensive_content_item.additional_properties = d
        return season_defensive_content_item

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
