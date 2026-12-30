from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.season_active_defensive_content_user_bloods_item import (
        SeasonActiveDefensiveContentUserBloodsItem,
    )


T = TypeVar("T", bound="SeasonActiveDefensiveContent")


@_attrs_define
class SeasonActiveDefensiveContent:
    """Active defensive seasonal content.

    Attributes:
        completion_points (int | Unset):
        is_active (bool | Unset):
        is_rated (bool | Unset):
        id (Any | Unset):
        name (Any | Unset):
        type_ (Any | Unset):
        avatar (Any | Unset):
        os (Any | Unset):
        category (Any | Unset):
        difficulty_text (Any | Unset):
        release_time (Any | Unset):
        is_released (Any | Unset):
        is_owned (Any | Unset):
        is_owned_user (Any | Unset):
        is_owned_root (Any | Unset):
        rating (Any | Unset):
        rating_count (Any | Unset):
        total_points (Any | Unset):
        blood_points (Any | Unset):
        user_blood_points (Any | Unset):
        user_own_points (Any | Unset):
        root_own_points (Any | Unset):
        user_bloods (list[SeasonActiveDefensiveContentUserBloodsItem] | Unset):
    """

    completion_points: int | Unset = UNSET
    is_active: bool | Unset = UNSET
    is_rated: bool | Unset = UNSET
    id: Any | Unset = UNSET
    name: Any | Unset = UNSET
    type_: Any | Unset = UNSET
    avatar: Any | Unset = UNSET
    os: Any | Unset = UNSET
    category: Any | Unset = UNSET
    difficulty_text: Any | Unset = UNSET
    release_time: Any | Unset = UNSET
    is_released: Any | Unset = UNSET
    is_owned: Any | Unset = UNSET
    is_owned_user: Any | Unset = UNSET
    is_owned_root: Any | Unset = UNSET
    rating: Any | Unset = UNSET
    rating_count: Any | Unset = UNSET
    total_points: Any | Unset = UNSET
    blood_points: Any | Unset = UNSET
    user_blood_points: Any | Unset = UNSET
    user_own_points: Any | Unset = UNSET
    root_own_points: Any | Unset = UNSET
    user_bloods: list[SeasonActiveDefensiveContentUserBloodsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        completion_points = self.completion_points

        is_active = self.is_active

        is_rated = self.is_rated

        id = self.id

        name = self.name

        type_ = self.type_

        avatar = self.avatar

        os = self.os

        category = self.category

        difficulty_text = self.difficulty_text

        release_time = self.release_time

        is_released = self.is_released

        is_owned = self.is_owned

        is_owned_user = self.is_owned_user

        is_owned_root = self.is_owned_root

        rating = self.rating

        rating_count = self.rating_count

        total_points = self.total_points

        blood_points = self.blood_points

        user_blood_points = self.user_blood_points

        user_own_points = self.user_own_points

        root_own_points = self.root_own_points

        user_bloods: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.user_bloods, Unset):
            user_bloods = []
            for user_bloods_item_data in self.user_bloods:
                user_bloods_item = user_bloods_item_data.to_dict()
                user_bloods.append(user_bloods_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if completion_points is not UNSET:
            field_dict["completion_points"] = completion_points
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if is_rated is not UNSET:
            field_dict["is_rated"] = is_rated
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if type_ is not UNSET:
            field_dict["type"] = type_
        if avatar is not UNSET:
            field_dict["avatar"] = avatar
        if os is not UNSET:
            field_dict["os"] = os
        if category is not UNSET:
            field_dict["category"] = category
        if difficulty_text is not UNSET:
            field_dict["difficulty_text"] = difficulty_text
        if release_time is not UNSET:
            field_dict["release_time"] = release_time
        if is_released is not UNSET:
            field_dict["is_released"] = is_released
        if is_owned is not UNSET:
            field_dict["is_owned"] = is_owned
        if is_owned_user is not UNSET:
            field_dict["is_owned_user"] = is_owned_user
        if is_owned_root is not UNSET:
            field_dict["is_owned_root"] = is_owned_root
        if rating is not UNSET:
            field_dict["rating"] = rating
        if rating_count is not UNSET:
            field_dict["rating_count"] = rating_count
        if total_points is not UNSET:
            field_dict["total_points"] = total_points
        if blood_points is not UNSET:
            field_dict["blood_points"] = blood_points
        if user_blood_points is not UNSET:
            field_dict["user_blood_points"] = user_blood_points
        if user_own_points is not UNSET:
            field_dict["user_own_points"] = user_own_points
        if root_own_points is not UNSET:
            field_dict["root_own_points"] = root_own_points
        if user_bloods is not UNSET:
            field_dict["user_bloods"] = user_bloods

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.season_active_defensive_content_user_bloods_item import (
            SeasonActiveDefensiveContentUserBloodsItem,
        )

        d = dict(src_dict)
        completion_points = d.pop("completion_points", UNSET)

        is_active = d.pop("is_active", UNSET)

        is_rated = d.pop("is_rated", UNSET)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        type_ = d.pop("type", UNSET)

        avatar = d.pop("avatar", UNSET)

        os = d.pop("os", UNSET)

        category = d.pop("category", UNSET)

        difficulty_text = d.pop("difficulty_text", UNSET)

        release_time = d.pop("release_time", UNSET)

        is_released = d.pop("is_released", UNSET)

        is_owned = d.pop("is_owned", UNSET)

        is_owned_user = d.pop("is_owned_user", UNSET)

        is_owned_root = d.pop("is_owned_root", UNSET)

        rating = d.pop("rating", UNSET)

        rating_count = d.pop("rating_count", UNSET)

        total_points = d.pop("total_points", UNSET)

        blood_points = d.pop("blood_points", UNSET)

        user_blood_points = d.pop("user_blood_points", UNSET)

        user_own_points = d.pop("user_own_points", UNSET)

        root_own_points = d.pop("root_own_points", UNSET)

        _user_bloods = d.pop("user_bloods", UNSET)
        user_bloods: list[SeasonActiveDefensiveContentUserBloodsItem] | Unset = UNSET
        if _user_bloods is not UNSET:
            user_bloods = []
            for user_bloods_item_data in _user_bloods:
                user_bloods_item = SeasonActiveDefensiveContentUserBloodsItem.from_dict(
                    user_bloods_item_data
                )

                user_bloods.append(user_bloods_item)

        season_active_defensive_content = cls(
            completion_points=completion_points,
            is_active=is_active,
            is_rated=is_rated,
            id=id,
            name=name,
            type_=type_,
            avatar=avatar,
            os=os,
            category=category,
            difficulty_text=difficulty_text,
            release_time=release_time,
            is_released=is_released,
            is_owned=is_owned,
            is_owned_user=is_owned_user,
            is_owned_root=is_owned_root,
            rating=rating,
            rating_count=rating_count,
            total_points=total_points,
            blood_points=blood_points,
            user_blood_points=user_blood_points,
            user_own_points=user_own_points,
            root_own_points=root_own_points,
            user_bloods=user_bloods,
        )

        season_active_defensive_content.additional_properties = d
        return season_active_defensive_content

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
