from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.university_invitations_source_response_original_item import (
        UniversityInvitationsSourceResponseOriginalItem,
    )


T = TypeVar("T", bound="UniversityInvitationsSourceResponse")


@_attrs_define
class UniversityInvitationsSourceResponse:
    """University invitations.

    Attributes:
        original (list[UniversityInvitationsSourceResponseOriginalItem] | Unset):
    """

    original: list[UniversityInvitationsSourceResponseOriginalItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        original: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.original, Unset):
            original = []
            for original_item_data in self.original:
                original_item = original_item_data.to_dict()
                original.append(original_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if original is not UNSET:
            field_dict["original"] = original

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.university_invitations_source_response_original_item import (
            UniversityInvitationsSourceResponseOriginalItem,
        )

        d = dict(src_dict)
        _original = d.pop("original", UNSET)
        original: list[UniversityInvitationsSourceResponseOriginalItem] | Unset = UNSET
        if _original is not UNSET:
            original = []
            for original_item_data in _original:
                original_item = (
                    UniversityInvitationsSourceResponseOriginalItem.from_dict(
                        original_item_data
                    )
                )

                original.append(original_item)

        university_invitations_source_response = cls(
            original=original,
        )

        university_invitations_source_response.additional_properties = d
        return university_invitations_source_response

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
