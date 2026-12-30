from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SourceUniversityUpdateRequest")


@_attrs_define
class SourceUniversityUpdateRequest:
    """
    Attributes:
        url (Any | Unset):
        description (Any | Unset):
        twitter (Any | Unset):
        facebook (Any | Unset):
        discord (Any | Unset):
        country (Any | Unset):
    """

    url: Any | Unset = UNSET
    description: Any | Unset = UNSET
    twitter: Any | Unset = UNSET
    facebook: Any | Unset = UNSET
    discord: Any | Unset = UNSET
    country: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        description = self.description

        twitter = self.twitter

        facebook = self.facebook

        discord = self.discord

        country = self.country

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if url is not UNSET:
            field_dict["url"] = url
        if description is not UNSET:
            field_dict["description"] = description
        if twitter is not UNSET:
            field_dict["twitter"] = twitter
        if facebook is not UNSET:
            field_dict["facebook"] = facebook
        if discord is not UNSET:
            field_dict["discord"] = discord
        if country is not UNSET:
            field_dict["country"] = country

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        url = d.pop("url", UNSET)

        description = d.pop("description", UNSET)

        twitter = d.pop("twitter", UNSET)

        facebook = d.pop("facebook", UNSET)

        discord = d.pop("discord", UNSET)

        country = d.pop("country", UNSET)

        source_university_update_request = cls(
            url=url,
            description=description,
            twitter=twitter,
            facebook=facebook,
            discord=discord,
            country=country,
        )

        source_university_update_request.additional_properties = d
        return source_university_update_request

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
