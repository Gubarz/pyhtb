from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UserDashboardChallenge")


@_attrs_define
class UserDashboardChallenge:
    """Dashboard challenge.

    Attributes:
        avatar (str | Unset): Relative asset path for the challenge category icon.
        avatar_url (str | Unset): Absolute URL for the challenge avatar.
        category_id (int | Unset): Numerical identifier for the challenge category.
        category_name (str | Unset): Name of the challenge category.
        difficulty (str | Unset): Challenge difficulty label.
        experience_points (int | Unset):
        id (int | Unset): Challenge identifier.
        name (str | Unset): Challenge display name.
        points (int | None | Unset): Points available for the challenge.
        progress (int | None | Unset): Completion percentage for the challenge if applicable.
        rating (float | Unset): Average user rating for the challenge.
        rating_count (int | Unset): Number of rating submissions.
        status (None | str | Unset): Availability label such as vip.
        type_ (str | Unset):
        url (str | Unset): Relative link to the challenge page.
        url_name (str | Unset): Challenge slug used in URLs.
    """

    avatar: str | Unset = UNSET
    avatar_url: str | Unset = UNSET
    category_id: int | Unset = UNSET
    category_name: str | Unset = UNSET
    difficulty: str | Unset = UNSET
    experience_points: int | Unset = UNSET
    id: int | Unset = UNSET
    name: str | Unset = UNSET
    points: int | None | Unset = UNSET
    progress: int | None | Unset = UNSET
    rating: float | Unset = UNSET
    rating_count: int | Unset = UNSET
    status: None | str | Unset = UNSET
    type_: str | Unset = UNSET
    url: str | Unset = UNSET
    url_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        avatar = self.avatar

        avatar_url = self.avatar_url

        category_id = self.category_id

        category_name = self.category_name

        difficulty = self.difficulty

        experience_points = self.experience_points

        id = self.id

        name = self.name

        points: int | None | Unset
        if isinstance(self.points, Unset):
            points = UNSET
        else:
            points = self.points

        progress: int | None | Unset
        if isinstance(self.progress, Unset):
            progress = UNSET
        else:
            progress = self.progress

        rating = self.rating

        rating_count = self.rating_count

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        type_ = self.type_

        url = self.url

        url_name = self.url_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if avatar is not UNSET:
            field_dict["avatar"] = avatar
        if avatar_url is not UNSET:
            field_dict["avatarUrl"] = avatar_url
        if category_id is not UNSET:
            field_dict["categoryID"] = category_id
        if category_name is not UNSET:
            field_dict["categoryName"] = category_name
        if difficulty is not UNSET:
            field_dict["difficulty"] = difficulty
        if experience_points is not UNSET:
            field_dict["experiencePoints"] = experience_points
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if points is not UNSET:
            field_dict["points"] = points
        if progress is not UNSET:
            field_dict["progress"] = progress
        if rating is not UNSET:
            field_dict["rating"] = rating
        if rating_count is not UNSET:
            field_dict["ratingCount"] = rating_count
        if status is not UNSET:
            field_dict["status"] = status
        if type_ is not UNSET:
            field_dict["type"] = type_
        if url is not UNSET:
            field_dict["url"] = url
        if url_name is not UNSET:
            field_dict["urlName"] = url_name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        avatar = d.pop("avatar", UNSET)

        avatar_url = d.pop("avatarUrl", UNSET)

        category_id = d.pop("categoryID", UNSET)

        category_name = d.pop("categoryName", UNSET)

        difficulty = d.pop("difficulty", UNSET)

        experience_points = d.pop("experiencePoints", UNSET)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        def _parse_points(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        points = _parse_points(d.pop("points", UNSET))

        def _parse_progress(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        progress = _parse_progress(d.pop("progress", UNSET))

        rating = d.pop("rating", UNSET)

        rating_count = d.pop("ratingCount", UNSET)

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        type_ = d.pop("type", UNSET)

        url = d.pop("url", UNSET)

        url_name = d.pop("urlName", UNSET)

        user_dashboard_challenge = cls(
            avatar=avatar,
            avatar_url=avatar_url,
            category_id=category_id,
            category_name=category_name,
            difficulty=difficulty,
            experience_points=experience_points,
            id=id,
            name=name,
            points=points,
            progress=progress,
            rating=rating,
            rating_count=rating_count,
            status=status,
            type_=type_,
            url=url,
            url_name=url_name,
        )

        user_dashboard_challenge.additional_properties = d
        return user_dashboard_challenge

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
