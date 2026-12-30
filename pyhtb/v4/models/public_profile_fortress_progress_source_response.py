from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.public_profile_fortress_progress_source_response_profile import (
        PublicProfileFortressProgressSourceResponseProfile,
    )


T = TypeVar("T", bound="PublicProfileFortressProgressSourceResponse")


@_attrs_define
class PublicProfileFortressProgressSourceResponse:
    """Public profile fortress progress.

    Attributes:
        profile (PublicProfileFortressProgressSourceResponseProfile | Unset):
    """

    profile: PublicProfileFortressProgressSourceResponseProfile | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        profile: dict[str, Any] | Unset = UNSET
        if not isinstance(self.profile, Unset):
            profile = self.profile.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if profile is not UNSET:
            field_dict["profile"] = profile

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.public_profile_fortress_progress_source_response_profile import (
            PublicProfileFortressProgressSourceResponseProfile,
        )

        d = dict(src_dict)
        _profile = d.pop("profile", UNSET)
        profile: PublicProfileFortressProgressSourceResponseProfile | Unset
        if isinstance(_profile, Unset):
            profile = UNSET
        else:
            profile = PublicProfileFortressProgressSourceResponseProfile.from_dict(
                _profile
            )

        public_profile_fortress_progress_source_response = cls(
            profile=profile,
        )

        public_profile_fortress_progress_source_response.additional_properties = d
        return public_profile_fortress_progress_source_response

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
