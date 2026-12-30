from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UserDashboardMachine")


@_attrs_define
class UserDashboardMachine:
    """Dashboard machine.

    Attributes:
        avatar (str | Unset): Relative asset path for the machine avatar.
        avatar_url (str | Unset): Absolute URL for the machine avatar.
        difficulty (str | Unset): Difficulty label as shown in the UI.
        experience_points (int | Unset):
        guided (bool | Unset): Whether the machine is part of a guided experience.
        id (int | Unset): Internal machine identifier.
        name (str | Unset): Machine display name.
        os (str | Unset): Operating system of the machine.
        points (int | None | Unset): Points awarded for the machine.
        progress (int | Unset): Overall completion percentage.
        rating (float | Unset): Average user rating.
        rating_count (int | Unset): Number of ratings submitted.
        root_flag (bool | Unset):
        status (None | str | Unset): Subscription requirement or availability label.
        tasks_completed (int | Unset): Tasks completed within the machine entry.
        tasks_total (int | Unset): Total tasks available for the machine entry.
        type_ (str | Unset): Machine status label (e.g., Active Machine).
        url (str | Unset): Relative link to the machine detail page.
        user_flag (bool | Unset):
    """

    avatar: str | Unset = UNSET
    avatar_url: str | Unset = UNSET
    difficulty: str | Unset = UNSET
    experience_points: int | Unset = UNSET
    guided: bool | Unset = UNSET
    id: int | Unset = UNSET
    name: str | Unset = UNSET
    os: str | Unset = UNSET
    points: int | None | Unset = UNSET
    progress: int | Unset = UNSET
    rating: float | Unset = UNSET
    rating_count: int | Unset = UNSET
    root_flag: bool | Unset = UNSET
    status: None | str | Unset = UNSET
    tasks_completed: int | Unset = UNSET
    tasks_total: int | Unset = UNSET
    type_: str | Unset = UNSET
    url: str | Unset = UNSET
    user_flag: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        avatar = self.avatar

        avatar_url = self.avatar_url

        difficulty = self.difficulty

        experience_points = self.experience_points

        guided = self.guided

        id = self.id

        name = self.name

        os = self.os

        points: int | None | Unset
        if isinstance(self.points, Unset):
            points = UNSET
        else:
            points = self.points

        progress = self.progress

        rating = self.rating

        rating_count = self.rating_count

        root_flag = self.root_flag

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        tasks_completed = self.tasks_completed

        tasks_total = self.tasks_total

        type_ = self.type_

        url = self.url

        user_flag = self.user_flag

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if avatar is not UNSET:
            field_dict["avatar"] = avatar
        if avatar_url is not UNSET:
            field_dict["avatarUrl"] = avatar_url
        if difficulty is not UNSET:
            field_dict["difficulty"] = difficulty
        if experience_points is not UNSET:
            field_dict["experiencePoints"] = experience_points
        if guided is not UNSET:
            field_dict["guided"] = guided
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if os is not UNSET:
            field_dict["os"] = os
        if points is not UNSET:
            field_dict["points"] = points
        if progress is not UNSET:
            field_dict["progress"] = progress
        if rating is not UNSET:
            field_dict["rating"] = rating
        if rating_count is not UNSET:
            field_dict["ratingCount"] = rating_count
        if root_flag is not UNSET:
            field_dict["root_flag"] = root_flag
        if status is not UNSET:
            field_dict["status"] = status
        if tasks_completed is not UNSET:
            field_dict["tasksCompleted"] = tasks_completed
        if tasks_total is not UNSET:
            field_dict["tasksTotal"] = tasks_total
        if type_ is not UNSET:
            field_dict["type"] = type_
        if url is not UNSET:
            field_dict["url"] = url
        if user_flag is not UNSET:
            field_dict["user_flag"] = user_flag

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        avatar = d.pop("avatar", UNSET)

        avatar_url = d.pop("avatarUrl", UNSET)

        difficulty = d.pop("difficulty", UNSET)

        experience_points = d.pop("experiencePoints", UNSET)

        guided = d.pop("guided", UNSET)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        os = d.pop("os", UNSET)

        def _parse_points(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        points = _parse_points(d.pop("points", UNSET))

        progress = d.pop("progress", UNSET)

        rating = d.pop("rating", UNSET)

        rating_count = d.pop("ratingCount", UNSET)

        root_flag = d.pop("root_flag", UNSET)

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        tasks_completed = d.pop("tasksCompleted", UNSET)

        tasks_total = d.pop("tasksTotal", UNSET)

        type_ = d.pop("type", UNSET)

        url = d.pop("url", UNSET)

        user_flag = d.pop("user_flag", UNSET)

        user_dashboard_machine = cls(
            avatar=avatar,
            avatar_url=avatar_url,
            difficulty=difficulty,
            experience_points=experience_points,
            guided=guided,
            id=id,
            name=name,
            os=os,
            points=points,
            progress=progress,
            rating=rating,
            rating_count=rating_count,
            root_flag=root_flag,
            status=status,
            tasks_completed=tasks_completed,
            tasks_total=tasks_total,
            type_=type_,
            url=url,
            user_flag=user_flag,
        )

        user_dashboard_machine.additional_properties = d
        return user_dashboard_machine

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
