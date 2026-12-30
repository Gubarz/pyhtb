from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProlabResetStatusSourceResponse")


@_attrs_define
class ProlabResetStatusSourceResponse:
    """Pro Lab reset status.

    Attributes:
        last_reverted (Any | Unset):
    """

    last_reverted: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        last_reverted = self.last_reverted

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if last_reverted is not UNSET:
            field_dict["last_reverted"] = last_reverted

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        last_reverted = d.pop("last_reverted", UNSET)

        prolab_reset_status_source_response = cls(
            last_reverted=last_reverted,
        )

        prolab_reset_status_source_response.additional_properties = d
        return prolab_reset_status_source_response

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
