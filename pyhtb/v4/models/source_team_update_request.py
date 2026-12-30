from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SourceTeamUpdateRequest")


@_attrs_define
class SourceTeamUpdateRequest:
    """
    Attributes:
        id (Any | Unset):
        name (Any | Unset):
        country (Any | Unset):
        description (Any | Unset):
        discord (Any | Unset):
        facebook (Any | Unset):
        motto (Any | Unset):
        public (Any | Unset):
        twitter (Any | Unset):
    """

    id: Any | Unset = UNSET
    name: Any | Unset = UNSET
    country: Any | Unset = UNSET
    description: Any | Unset = UNSET
    discord: Any | Unset = UNSET
    facebook: Any | Unset = UNSET
    motto: Any | Unset = UNSET
    public: Any | Unset = UNSET
    twitter: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        country = self.country

        description = self.description

        discord = self.discord

        facebook = self.facebook

        motto = self.motto

        public = self.public

        twitter = self.twitter

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if country is not UNSET:
            field_dict["country"] = country
        if description is not UNSET:
            field_dict["description"] = description
        if discord is not UNSET:
            field_dict["discord"] = discord
        if facebook is not UNSET:
            field_dict["facebook"] = facebook
        if motto is not UNSET:
            field_dict["motto"] = motto
        if public is not UNSET:
            field_dict["public"] = public
        if twitter is not UNSET:
            field_dict["twitter"] = twitter

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        country = d.pop("country", UNSET)

        description = d.pop("description", UNSET)

        discord = d.pop("discord", UNSET)

        facebook = d.pop("facebook", UNSET)

        motto = d.pop("motto", UNSET)

        public = d.pop("public", UNSET)

        twitter = d.pop("twitter", UNSET)

        source_team_update_request = cls(
            id=id,
            name=name,
            country=country,
            description=description,
            discord=discord,
            facebook=facebook,
            motto=motto,
            public=public,
            twitter=twitter,
        )

        source_team_update_request.additional_properties = d
        return source_team_update_request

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
