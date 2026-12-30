from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UserDashboardProlab")


@_attrs_define
class UserDashboardProlab:
    """Dashboard Pro Lab.

    Attributes:
        avatar (str | Unset): Relative asset path for the lab image.
        avatar_url (str | Unset): Absolute URL for the lab image.
        category_name (str | Unset): Track or certification name associated with the lab.
        difficulty (str | Unset): Reported difficulty for the lab.
        id (int | Unset): Pro Lab identifier.
        identifier (str | Unset): Short identifier or slug.
        mini (bool | Unset): Is item a mini-prolab or not
        name (str | Unset): Pro Lab display name.
        progress (int | Unset): Completion percentage inside the lab.
        rating (float | Unset): Average participant rating.
        rating_count (int | Unset): Number of participant ratings.
        status (str | Unset):
        tasks_completed (int | Unset): Completed task count.
        tasks_total (int | Unset): Total task count.
        type_ (str | Unset):
        url (str | Unset): Relative link to the Pro Lab overview.
    """

    avatar: str | Unset = UNSET
    avatar_url: str | Unset = UNSET
    category_name: str | Unset = UNSET
    difficulty: str | Unset = UNSET
    id: int | Unset = UNSET
    identifier: str | Unset = UNSET
    mini: bool | Unset = UNSET
    name: str | Unset = UNSET
    progress: int | Unset = UNSET
    rating: float | Unset = UNSET
    rating_count: int | Unset = UNSET
    status: str | Unset = UNSET
    tasks_completed: int | Unset = UNSET
    tasks_total: int | Unset = UNSET
    type_: str | Unset = UNSET
    url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        avatar = self.avatar

        avatar_url = self.avatar_url

        category_name = self.category_name

        difficulty = self.difficulty

        id = self.id

        identifier = self.identifier

        mini = self.mini

        name = self.name

        progress = self.progress

        rating = self.rating

        rating_count = self.rating_count

        status = self.status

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
        if category_name is not UNSET:
            field_dict["categoryName"] = category_name
        if difficulty is not UNSET:
            field_dict["difficulty"] = difficulty
        if id is not UNSET:
            field_dict["id"] = id
        if identifier is not UNSET:
            field_dict["identifier"] = identifier
        if mini is not UNSET:
            field_dict["mini"] = mini
        if name is not UNSET:
            field_dict["name"] = name
        if progress is not UNSET:
            field_dict["progress"] = progress
        if rating is not UNSET:
            field_dict["rating"] = rating
        if rating_count is not UNSET:
            field_dict["ratingCount"] = rating_count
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

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        avatar = d.pop("avatar", UNSET)

        avatar_url = d.pop("avatarUrl", UNSET)

        category_name = d.pop("categoryName", UNSET)

        difficulty = d.pop("difficulty", UNSET)

        id = d.pop("id", UNSET)

        identifier = d.pop("identifier", UNSET)

        mini = d.pop("mini", UNSET)

        name = d.pop("name", UNSET)

        progress = d.pop("progress", UNSET)

        rating = d.pop("rating", UNSET)

        rating_count = d.pop("ratingCount", UNSET)

        status = d.pop("status", UNSET)

        tasks_completed = d.pop("tasksCompleted", UNSET)

        tasks_total = d.pop("tasksTotal", UNSET)

        type_ = d.pop("type", UNSET)

        url = d.pop("url", UNSET)

        user_dashboard_prolab = cls(
            avatar=avatar,
            avatar_url=avatar_url,
            category_name=category_name,
            difficulty=difficulty,
            id=id,
            identifier=identifier,
            mini=mini,
            name=name,
            progress=progress,
            rating=rating,
            rating_count=rating_count,
            status=status,
            tasks_completed=tasks_completed,
            tasks_total=tasks_total,
            type_=type_,
            url=url,
        )

        user_dashboard_prolab.additional_properties = d
        return user_dashboard_prolab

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
