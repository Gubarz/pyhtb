from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.public_team_info_source_response_captain import (
        PublicTeamInfoSourceResponseCaptain,
    )


T = TypeVar("T", bound="PublicTeamInfoSourceResponse")


@_attrs_define
class PublicTeamInfoSourceResponse:
    """Public team info.

    Attributes:
        id (int | Unset):
        name (str | Unset):
        avatar_url (str | Unset):
        country_code (str | Unset):
        country_name (str | Unset):
        motto (str | Unset):
        description (str | Unset):
        facebook (None | str | Unset):
        twitter (None | str | Unset):
        discord (str | Unset):
        is_respected (Any | Unset):
        join_request_sent (Any | Unset):
        captain (PublicTeamInfoSourceResponseCaptain | Unset):
        can_delete_avatar (bool | Unset):
        cover_image_url (None | str | Unset):
        points (int | Unset):
        public (bool | Unset):
    """

    id: int | Unset = UNSET
    name: str | Unset = UNSET
    avatar_url: str | Unset = UNSET
    country_code: str | Unset = UNSET
    country_name: str | Unset = UNSET
    motto: str | Unset = UNSET
    description: str | Unset = UNSET
    facebook: None | str | Unset = UNSET
    twitter: None | str | Unset = UNSET
    discord: str | Unset = UNSET
    is_respected: Any | Unset = UNSET
    join_request_sent: Any | Unset = UNSET
    captain: PublicTeamInfoSourceResponseCaptain | Unset = UNSET
    can_delete_avatar: bool | Unset = UNSET
    cover_image_url: None | str | Unset = UNSET
    points: int | Unset = UNSET
    public: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        avatar_url = self.avatar_url

        country_code = self.country_code

        country_name = self.country_name

        motto = self.motto

        description = self.description

        facebook: None | str | Unset
        if isinstance(self.facebook, Unset):
            facebook = UNSET
        else:
            facebook = self.facebook

        twitter: None | str | Unset
        if isinstance(self.twitter, Unset):
            twitter = UNSET
        else:
            twitter = self.twitter

        discord = self.discord

        is_respected = self.is_respected

        join_request_sent = self.join_request_sent

        captain: dict[str, Any] | Unset = UNSET
        if not isinstance(self.captain, Unset):
            captain = self.captain.to_dict()

        can_delete_avatar = self.can_delete_avatar

        cover_image_url: None | str | Unset
        if isinstance(self.cover_image_url, Unset):
            cover_image_url = UNSET
        else:
            cover_image_url = self.cover_image_url

        points = self.points

        public = self.public

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if avatar_url is not UNSET:
            field_dict["avatar_url"] = avatar_url
        if country_code is not UNSET:
            field_dict["country_code"] = country_code
        if country_name is not UNSET:
            field_dict["country_name"] = country_name
        if motto is not UNSET:
            field_dict["motto"] = motto
        if description is not UNSET:
            field_dict["description"] = description
        if facebook is not UNSET:
            field_dict["facebook"] = facebook
        if twitter is not UNSET:
            field_dict["twitter"] = twitter
        if discord is not UNSET:
            field_dict["discord"] = discord
        if is_respected is not UNSET:
            field_dict["is_respected"] = is_respected
        if join_request_sent is not UNSET:
            field_dict["join_request_sent"] = join_request_sent
        if captain is not UNSET:
            field_dict["captain"] = captain
        if can_delete_avatar is not UNSET:
            field_dict["can_delete_avatar"] = can_delete_avatar
        if cover_image_url is not UNSET:
            field_dict["cover_image_url"] = cover_image_url
        if points is not UNSET:
            field_dict["points"] = points
        if public is not UNSET:
            field_dict["public"] = public

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.public_team_info_source_response_captain import (
            PublicTeamInfoSourceResponseCaptain,
        )

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        avatar_url = d.pop("avatar_url", UNSET)

        country_code = d.pop("country_code", UNSET)

        country_name = d.pop("country_name", UNSET)

        motto = d.pop("motto", UNSET)

        description = d.pop("description", UNSET)

        def _parse_facebook(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        facebook = _parse_facebook(d.pop("facebook", UNSET))

        def _parse_twitter(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        twitter = _parse_twitter(d.pop("twitter", UNSET))

        discord = d.pop("discord", UNSET)

        is_respected = d.pop("is_respected", UNSET)

        join_request_sent = d.pop("join_request_sent", UNSET)

        _captain = d.pop("captain", UNSET)
        captain: PublicTeamInfoSourceResponseCaptain | Unset
        if isinstance(_captain, Unset):
            captain = UNSET
        else:
            captain = PublicTeamInfoSourceResponseCaptain.from_dict(_captain)

        can_delete_avatar = d.pop("can_delete_avatar", UNSET)

        def _parse_cover_image_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cover_image_url = _parse_cover_image_url(d.pop("cover_image_url", UNSET))

        points = d.pop("points", UNSET)

        public = d.pop("public", UNSET)

        public_team_info_source_response = cls(
            id=id,
            name=name,
            avatar_url=avatar_url,
            country_code=country_code,
            country_name=country_name,
            motto=motto,
            description=description,
            facebook=facebook,
            twitter=twitter,
            discord=discord,
            is_respected=is_respected,
            join_request_sent=join_request_sent,
            captain=captain,
            can_delete_avatar=can_delete_avatar,
            cover_image_url=cover_image_url,
            points=points,
            public=public,
        )

        public_team_info_source_response.additional_properties = d
        return public_team_info_source_response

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
