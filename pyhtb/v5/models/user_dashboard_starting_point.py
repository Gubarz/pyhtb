from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UserDashboardStartingPoint")


@_attrs_define
class UserDashboardStartingPoint:
    """Dashboard Starting Point content.

    Attributes:
        description (str | Unset): Short tier description shown in the dashboard.
        completion_percentage (int | Unset): Overall completion percentage for the tier.
        free_machine_completion_percentage (int | Unset): Completion percentage for free machines within the tier.
        avatar (str | Unset): Relative asset path for the tier avatar.
        avatar_url (str | Unset): Absolute URL to the tier avatar.
        progress (int | Unset): Percentage progress toward finishing the tier.
        tasks_completed (int | Unset): Number of tasks completed.
        tasks_total (int | Unset): Total number of tasks available.
        id (int | Unset): Tier identifier.
        name (str | Unset): Tier display name.
        type_ (str | Unset): Resource type label (e.g., Starting Point).
    """

    description: str | Unset = UNSET
    completion_percentage: int | Unset = UNSET
    free_machine_completion_percentage: int | Unset = UNSET
    avatar: str | Unset = UNSET
    avatar_url: str | Unset = UNSET
    progress: int | Unset = UNSET
    tasks_completed: int | Unset = UNSET
    tasks_total: int | Unset = UNSET
    id: int | Unset = UNSET
    name: str | Unset = UNSET
    type_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        completion_percentage = self.completion_percentage

        free_machine_completion_percentage = self.free_machine_completion_percentage

        avatar = self.avatar

        avatar_url = self.avatar_url

        progress = self.progress

        tasks_completed = self.tasks_completed

        tasks_total = self.tasks_total

        id = self.id

        name = self.name

        type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if description is not UNSET:
            field_dict["description"] = description
        if completion_percentage is not UNSET:
            field_dict["completionPercentage"] = completion_percentage
        if free_machine_completion_percentage is not UNSET:
            field_dict["freeMachineCompletionPercentage"] = (
                free_machine_completion_percentage
            )
        if avatar is not UNSET:
            field_dict["avatar"] = avatar
        if avatar_url is not UNSET:
            field_dict["avatarUrl"] = avatar_url
        if progress is not UNSET:
            field_dict["progress"] = progress
        if tasks_completed is not UNSET:
            field_dict["tasksCompleted"] = tasks_completed
        if tasks_total is not UNSET:
            field_dict["tasksTotal"] = tasks_total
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
        description = d.pop("description", UNSET)

        completion_percentage = d.pop("completionPercentage", UNSET)

        free_machine_completion_percentage = d.pop(
            "freeMachineCompletionPercentage", UNSET
        )

        avatar = d.pop("avatar", UNSET)

        avatar_url = d.pop("avatarUrl", UNSET)

        progress = d.pop("progress", UNSET)

        tasks_completed = d.pop("tasksCompleted", UNSET)

        tasks_total = d.pop("tasksTotal", UNSET)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        type_ = d.pop("type", UNSET)

        user_dashboard_starting_point = cls(
            description=description,
            completion_percentage=completion_percentage,
            free_machine_completion_percentage=free_machine_completion_percentage,
            avatar=avatar,
            avatar_url=avatar_url,
            progress=progress,
            tasks_completed=tasks_completed,
            tasks_total=tasks_total,
            id=id,
            name=name,
            type_=type_,
        )

        user_dashboard_starting_point.additional_properties = d
        return user_dashboard_starting_point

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
