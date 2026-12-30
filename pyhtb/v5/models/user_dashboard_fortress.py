from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UserDashboardFortress")


@_attrs_define
class UserDashboardFortress:
    """Dashboard fortress.

    Attributes:
        points (int | Unset): Points available for the fortress.
        avatar_url (str | Unset): Absolute URL for the fortress avatar.
        solves_count (int | Unset): Number of user solves recorded.
        tasks_completed (int | Unset): Completed fortress tasks.
        tasks_total (int | Unset): Total fortress tasks.
        progress (int | Unset): Completion percentage for the fortress.
        id (int | Unset): Fortress identifier.
        name (str | Unset): Fortress display name.
        type_ (str | Unset): Resource type label (e.g., Fortress).
    """

    points: int | Unset = UNSET
    avatar_url: str | Unset = UNSET
    solves_count: int | Unset = UNSET
    tasks_completed: int | Unset = UNSET
    tasks_total: int | Unset = UNSET
    progress: int | Unset = UNSET
    id: int | Unset = UNSET
    name: str | Unset = UNSET
    type_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        points = self.points

        avatar_url = self.avatar_url

        solves_count = self.solves_count

        tasks_completed = self.tasks_completed

        tasks_total = self.tasks_total

        progress = self.progress

        id = self.id

        name = self.name

        type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if points is not UNSET:
            field_dict["points"] = points
        if avatar_url is not UNSET:
            field_dict["avatarUrl"] = avatar_url
        if solves_count is not UNSET:
            field_dict["solvesCount"] = solves_count
        if tasks_completed is not UNSET:
            field_dict["tasksCompleted"] = tasks_completed
        if tasks_total is not UNSET:
            field_dict["tasksTotal"] = tasks_total
        if progress is not UNSET:
            field_dict["progress"] = progress
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        points = d.pop("points", UNSET)

        avatar_url = d.pop("avatarUrl", UNSET)

        solves_count = d.pop("solvesCount", UNSET)

        tasks_completed = d.pop("tasksCompleted", UNSET)

        tasks_total = d.pop("tasksTotal", UNSET)

        progress = d.pop("progress", UNSET)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        type_ = d.pop("type", UNSET)

        user_dashboard_fortress = cls(
            points=points,
            avatar_url=avatar_url,
            solves_count=solves_count,
            tasks_completed=tasks_completed,
            tasks_total=tasks_total,
            progress=progress,
            id=id,
            name=name,
            type_=type_,
        )

        user_dashboard_fortress.additional_properties = d
        return user_dashboard_fortress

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
