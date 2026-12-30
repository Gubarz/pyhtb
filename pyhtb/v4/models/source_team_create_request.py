from __future__ import annotations

from collections.abc import Mapping
from io import BytesIO
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..types import UNSET, File, FileTypes, Unset

T = TypeVar("T", bound="SourceTeamCreateRequest")


@_attrs_define
class SourceTeamCreateRequest:
    """
    Attributes:
        name (Any | Unset):
        country (Any | Unset):
        description (Any | Unset):
        discord (Any | Unset):
        twitter (Any | Unset):
        facebook (Any | Unset):
        motto (Any | Unset):
        public (str | Unset): Team visibility, encoded as "1" for public or "0" for private.
        avatar (File | Unset): Team avatar image.
        cover_image (File | Unset): Team cover image.
    """

    name: Any | Unset = UNSET
    country: Any | Unset = UNSET
    description: Any | Unset = UNSET
    discord: Any | Unset = UNSET
    twitter: Any | Unset = UNSET
    facebook: Any | Unset = UNSET
    motto: Any | Unset = UNSET
    public: str | Unset = UNSET
    avatar: File | Unset = UNSET
    cover_image: File | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        country = self.country

        description = self.description

        discord = self.discord

        twitter = self.twitter

        facebook = self.facebook

        motto = self.motto

        public = self.public

        avatar: FileTypes | Unset = UNSET
        if not isinstance(self.avatar, Unset):
            avatar = self.avatar.to_tuple()

        cover_image: FileTypes | Unset = UNSET
        if not isinstance(self.cover_image, Unset):
            cover_image = self.cover_image.to_tuple()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if country is not UNSET:
            field_dict["country"] = country
        if description is not UNSET:
            field_dict["description"] = description
        if discord is not UNSET:
            field_dict["discord"] = discord
        if twitter is not UNSET:
            field_dict["twitter"] = twitter
        if facebook is not UNSET:
            field_dict["facebook"] = facebook
        if motto is not UNSET:
            field_dict["motto"] = motto
        if public is not UNSET:
            field_dict["public"] = public
        if avatar is not UNSET:
            field_dict["avatar"] = avatar
        if cover_image is not UNSET:
            field_dict["cover_image"] = cover_image

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.name, Unset):
            files.append(("name", (None, str(self.name).encode(), "text/plain")))

        if not isinstance(self.country, Unset):
            files.append(("country", (None, str(self.country).encode(), "text/plain")))

        if not isinstance(self.description, Unset):
            files.append(
                ("description", (None, str(self.description).encode(), "text/plain"))
            )

        if not isinstance(self.discord, Unset):
            files.append(("discord", (None, str(self.discord).encode(), "text/plain")))

        if not isinstance(self.twitter, Unset):
            files.append(("twitter", (None, str(self.twitter).encode(), "text/plain")))

        if not isinstance(self.facebook, Unset):
            files.append(
                ("facebook", (None, str(self.facebook).encode(), "text/plain"))
            )

        if not isinstance(self.motto, Unset):
            files.append(("motto", (None, str(self.motto).encode(), "text/plain")))

        if not isinstance(self.public, Unset):
            files.append(("public", (None, str(self.public).encode(), "text/plain")))

        if not isinstance(self.avatar, Unset):
            files.append(("avatar", self.avatar.to_tuple()))

        if not isinstance(self.cover_image, Unset):
            files.append(("cover_image", self.cover_image.to_tuple()))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        country = d.pop("country", UNSET)

        description = d.pop("description", UNSET)

        discord = d.pop("discord", UNSET)

        twitter = d.pop("twitter", UNSET)

        facebook = d.pop("facebook", UNSET)

        motto = d.pop("motto", UNSET)

        public = d.pop("public", UNSET)

        _avatar = d.pop("avatar", UNSET)
        avatar: File | Unset
        if isinstance(_avatar, Unset):
            avatar = UNSET
        else:
            avatar = File(payload=BytesIO(_avatar))

        _cover_image = d.pop("cover_image", UNSET)
        cover_image: File | Unset
        if isinstance(_cover_image, Unset):
            cover_image = UNSET
        else:
            cover_image = File(payload=BytesIO(_cover_image))

        source_team_create_request = cls(
            name=name,
            country=country,
            description=description,
            discord=discord,
            twitter=twitter,
            facebook=facebook,
            motto=motto,
            public=public,
            avatar=avatar,
            cover_image=cover_image,
        )

        source_team_create_request.additional_properties = d
        return source_team_create_request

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
