from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UserDashboardTrack")


@_attrs_define
class UserDashboardTrack:
    """Dashboard track.

    Attributes:
        avatar (str | Unset): Relative asset path for the track image.
        avatar_url (str | Unset): Absolute URL for the track image.
        difficulty (str | Unset): Difficulty level assigned to the track.
        id (int | Unset): Track identifier.
        like_count (int | Unset): Number of likes.
        name (str | Unset): Track display name.
        progress (int | Unset): Completion percentage inside the track.
        tasks_completed (int | Unset): Number of completed tasks.
        tasks_total (int | Unset): Total number of tasks.
        type_ (str | Unset):
        url (str | Unset): Relative link to the track landing page.
    """

    avatar: str | Unset = UNSET
    avatar_url: str | Unset = UNSET
    difficulty: str | Unset = UNSET
    id: int | Unset = UNSET
    like_count: int | Unset = UNSET
    name: str | Unset = UNSET
    progress: int | Unset = UNSET
    tasks_completed: int | Unset = UNSET
    tasks_total: int | Unset = UNSET
    type_: str | Unset = UNSET
    url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        avatar = self.avatar

        avatar_url = self.avatar_url

        difficulty = self.difficulty

        id = self.id

        like_count = self.like_count

        name = self.name

        progress = self.progress

        tasks_completed = self.tasks_completed

        tasks_total = self.tasks_total

        type_ = self.type_

        url = self.url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if avatar is not UNSET:
            field_dict["avatar"] = avatar
        if avatar_url is not UNSET:
            field_dict["avatarUrl"] = avatar_url
        if difficulty is not UNSET:
            field_dict["difficulty"] = difficulty
        if id is not UNSET:
            field_dict["id"] = id
        if like_count is not UNSET:
            field_dict["likeCount"] = like_count
        if name is not UNSET:
            field_dict["name"] = name
        if progress is not UNSET:
            field_dict["progress"] = progress
        if tasks_completed is not UNSET:
            field_dict["tasksCompleted"] = tasks_completed
        if tasks_total is not UNSET:
            field_dict["tasksTotal"] = tasks_total
        if type_ is not UNSET:
            field_dict["type"] = type_
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        avatar = d.pop("avatar", UNSET)

        avatar_url = d.pop("avatarUrl", UNSET)

        difficulty = d.pop("difficulty", UNSET)

        id = d.pop("id", UNSET)

        like_count = d.pop("likeCount", UNSET)

        name = d.pop("name", UNSET)

        progress = d.pop("progress", UNSET)

        tasks_completed = d.pop("tasksCompleted", UNSET)

        tasks_total = d.pop("tasksTotal", UNSET)

        type_ = d.pop("type", UNSET)

        url = d.pop("url", UNSET)

        user_dashboard_track = cls(
            avatar=avatar,
            avatar_url=avatar_url,
            difficulty=difficulty,
            id=id,
            like_count=like_count,
            name=name,
            progress=progress,
            tasks_completed=tasks_completed,
            tasks_total=tasks_total,
            type_=type_,
            url=url,
        )

        user_dashboard_track.additional_properties = d
        return user_dashboard_track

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
