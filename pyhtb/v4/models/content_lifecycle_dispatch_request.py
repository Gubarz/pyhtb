from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ContentLifecycleDispatchRequest")


@_attrs_define
class ContentLifecycleDispatchRequest:
    """
    Attributes:
        id (Any | Unset): Identifier of the content associated with the event.
        content_type (str | Unset):
        event_type (str | Unset):
    """

    id: Any | Unset = UNSET
    content_type: str | Unset = UNSET
    event_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        content_type = self.content_type

        event_type = self.event_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if content_type is not UNSET:
            field_dict["content_type"] = content_type
        if event_type is not UNSET:
            field_dict["event_type"] = event_type

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        content_type = d.pop("content_type", UNSET)

        event_type = d.pop("event_type", UNSET)

        content_lifecycle_dispatch_request = cls(
            id=id,
            content_type=content_type,
            event_type=event_type,
        )

        content_lifecycle_dispatch_request.additional_properties = d
        return content_lifecycle_dispatch_request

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
