from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.public_profile_prolab_progress_source_response_profile_prolabs_item import (
        PublicProfileProlabProgressSourceResponseProfileProlabsItem,
    )


T = TypeVar("T", bound="PublicProfileProlabProgressSourceResponseProfile")


@_attrs_define
class PublicProfileProlabProgressSourceResponseProfile:
    """
    Attributes:
        prolabs (list[PublicProfileProlabProgressSourceResponseProfileProlabsItem] | Unset):
    """

    prolabs: (
        list[PublicProfileProlabProgressSourceResponseProfileProlabsItem] | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        prolabs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.prolabs, Unset):
            prolabs = []
            for prolabs_item_data in self.prolabs:
                prolabs_item = prolabs_item_data.to_dict()
                prolabs.append(prolabs_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if prolabs is not UNSET:
            field_dict["prolabs"] = prolabs

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.public_profile_prolab_progress_source_response_profile_prolabs_item import (
            PublicProfileProlabProgressSourceResponseProfileProlabsItem,
        )

        d = dict(src_dict)
        _prolabs = d.pop("prolabs", UNSET)
        prolabs: (
            list[PublicProfileProlabProgressSourceResponseProfileProlabsItem] | Unset
        ) = UNSET
        if _prolabs is not UNSET:
            prolabs = []
            for prolabs_item_data in _prolabs:
                prolabs_item = PublicProfileProlabProgressSourceResponseProfileProlabsItem.from_dict(
                    prolabs_item_data
                )

                prolabs.append(prolabs_item)

        public_profile_prolab_progress_source_response_profile = cls(
            prolabs=prolabs,
        )

        public_profile_prolab_progress_source_response_profile.additional_properties = d
        return public_profile_prolab_progress_source_response_profile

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
