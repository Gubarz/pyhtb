from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UserMachineSubmissionsSourceResponse")


@_attrs_define
class UserMachineSubmissionsSourceResponse:
    """User machine submissions.

    Attributes:
        submission_machines (list[Any] | Unset):
    """

    submission_machines: list[Any] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        submission_machines: list[Any] | Unset = UNSET
        if not isinstance(self.submission_machines, Unset):
            submission_machines = self.submission_machines

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if submission_machines is not UNSET:
            field_dict["submission_machines"] = submission_machines

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        submission_machines = cast(list[Any], d.pop("submission_machines", UNSET))

        user_machine_submissions_source_response = cls(
            submission_machines=submission_machines,
        )

        user_machine_submissions_source_response.additional_properties = d
        return user_machine_submissions_source_response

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
