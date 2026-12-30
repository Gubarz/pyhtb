from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.season_content_response_data import SeasonContentResponseData


T = TypeVar("T", bound="SeasonContentResponse")


@_attrs_define
class SeasonContentResponse:
    """Offensive and defensive content collections for a season.

    Attributes:
        data (SeasonContentResponseData | Unset):
    """

    data: SeasonContentResponseData | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if data is not UNSET:
            field_dict["data"] = data

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.season_content_response_data import SeasonContentResponseData

        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: SeasonContentResponseData | Unset
        if isinstance(_data, Unset):
            data = UNSET
        else:
            data = SeasonContentResponseData.from_dict(_data)

        season_content_response = cls(
            data=data,
        )

        season_content_response.additional_properties = d
        return season_content_response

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
