from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineWalkthroughSubmission")


@_attrs_define
class MachineWalkthroughSubmission:
    """
    Attributes:
        language_id (float | Unset): Language ID for the walkthrough.
        machine_id (Any | Unset): ID of the machine covered by the walkthrough.
        url (str | Unset): Walkthrough URL after trimming whitespace.
    """

    language_id: float | Unset = UNSET
    machine_id: Any | Unset = UNSET
    url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        language_id = self.language_id

        machine_id = self.machine_id

        url = self.url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if language_id is not UNSET:
            field_dict["language_id"] = language_id
        if machine_id is not UNSET:
            field_dict["machine_id"] = machine_id
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        language_id = d.pop("language_id", UNSET)

        machine_id = d.pop("machine_id", UNSET)

        url = d.pop("url", UNSET)

        machine_walkthrough_submission = cls(
            language_id=language_id,
            machine_id=machine_id,
            url=url,
        )

        machine_walkthrough_submission.additional_properties = d
        return machine_walkthrough_submission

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
