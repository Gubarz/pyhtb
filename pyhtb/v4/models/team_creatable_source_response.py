from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TeamCreatableSourceResponse")


@_attrs_define
class TeamCreatableSourceResponse:
    """Team creation eligibility.

    Attributes:
        can_create_team (bool | Unset):
        message (str | Unset):
    """

    can_create_team: bool | Unset = UNSET
    message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        can_create_team = self.can_create_team

        message = self.message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if can_create_team is not UNSET:
            field_dict["canCreateTeam"] = can_create_team
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        can_create_team = d.pop("canCreateTeam", UNSET)

        message = d.pop("message", UNSET)

        team_creatable_source_response = cls(
            can_create_team=can_create_team,
            message=message,
        )

        team_creatable_source_response.additional_properties = d
        return team_creatable_source_response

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
