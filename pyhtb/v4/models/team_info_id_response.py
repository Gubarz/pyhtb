from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.user_basic_info_thumb_type_0 import UserBasicInfoThumbType0


T = TypeVar("T", bound="TeamInfoIdResponse")


@_attrs_define
class TeamInfoIdResponse:
    """Schema definition for Team Info Id Response

    Attributes:
        avatar_url (str | Unset):
        can_delete_avatar (bool | Unset):
        captain (None | Unset | UserBasicInfoThumbType0):
        country_code (None | str | Unset):
        country_name (str | Unset):
        cover_image_url (None | str | Unset):
        description (None | str | Unset):
        discord (None | str | Unset):
        facebook (None | str | Unset):
        id (int | Unset):
        is_respected (bool | Unset):
        join_request_sent (bool | Unset):
        motto (str | Unset):
        name (str | Unset):
        points (int | Unset):
        public (bool | Unset):
        twitter (None | str | Unset):
    """

    avatar_url: str | Unset = UNSET
    can_delete_avatar: bool | Unset = UNSET
    captain: None | Unset | UserBasicInfoThumbType0 = UNSET
    country_code: None | str | Unset = UNSET
    country_name: str | Unset = UNSET
    cover_image_url: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    discord: None | str | Unset = UNSET
    facebook: None | str | Unset = UNSET
    id: int | Unset = UNSET
    is_respected: bool | Unset = UNSET
    join_request_sent: bool | Unset = UNSET
    motto: str | Unset = UNSET
    name: str | Unset = UNSET
    points: int | Unset = UNSET
    public: bool | Unset = UNSET
    twitter: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.user_basic_info_thumb_type_0 import UserBasicInfoThumbType0

        avatar_url = self.avatar_url

        can_delete_avatar = self.can_delete_avatar

        captain: dict[str, Any] | None | Unset
        if isinstance(self.captain, Unset):
            captain = UNSET
        elif isinstance(self.captain, UserBasicInfoThumbType0):
            captain = self.captain.to_dict()
        else:
            captain = self.captain

        country_code: None | str | Unset
        if isinstance(self.country_code, Unset):
            country_code = UNSET
        else:
            country_code = self.country_code

        country_name = self.country_name

        cover_image_url: None | str | Unset
        if isinstance(self.cover_image_url, Unset):
            cover_image_url = UNSET
        else:
            cover_image_url = self.cover_image_url

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        discord: None | str | Unset
        if isinstance(self.discord, Unset):
            discord = UNSET
        else:
            discord = self.discord

        facebook: None | str | Unset
        if isinstance(self.facebook, Unset):
            facebook = UNSET
        else:
            facebook = self.facebook

        id = self.id

        is_respected = self.is_respected

        join_request_sent = self.join_request_sent

        motto = self.motto

        name = self.name

        points = self.points

        public = self.public

        twitter: None | str | Unset
        if isinstance(self.twitter, Unset):
            twitter = UNSET
        else:
            twitter = self.twitter

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if avatar_url is not UNSET:
            field_dict["avatar_url"] = avatar_url
        if can_delete_avatar is not UNSET:
            field_dict["can_delete_avatar"] = can_delete_avatar
        if captain is not UNSET:
            field_dict["captain"] = captain
        if country_code is not UNSET:
            field_dict["country_code"] = country_code
        if country_name is not UNSET:
            field_dict["country_name"] = country_name
        if cover_image_url is not UNSET:
            field_dict["cover_image_url"] = cover_image_url
        if description is not UNSET:
            field_dict["description"] = description
        if discord is not UNSET:
            field_dict["discord"] = discord
        if facebook is not UNSET:
            field_dict["facebook"] = facebook
        if id is not UNSET:
            field_dict["id"] = id
        if is_respected is not UNSET:
            field_dict["is_respected"] = is_respected
        if join_request_sent is not UNSET:
            field_dict["join_request_sent"] = join_request_sent
        if motto is not UNSET:
            field_dict["motto"] = motto
        if name is not UNSET:
            field_dict["name"] = name
        if points is not UNSET:
            field_dict["points"] = points
        if public is not UNSET:
            field_dict["public"] = public
        if twitter is not UNSET:
            field_dict["twitter"] = twitter

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.user_basic_info_thumb_type_0 import UserBasicInfoThumbType0

        d = dict(src_dict)
        avatar_url = d.pop("avatar_url", UNSET)

        can_delete_avatar = d.pop("can_delete_avatar", UNSET)

        def _parse_captain(data: object) -> None | Unset | UserBasicInfoThumbType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_user_basic_info_thumb_type_0 = (
                    UserBasicInfoThumbType0.from_dict(data)
                )

                return componentsschemas_user_basic_info_thumb_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UserBasicInfoThumbType0, data)

        captain = _parse_captain(d.pop("captain", UNSET))

        def _parse_country_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        country_code = _parse_country_code(d.pop("country_code", UNSET))

        country_name = d.pop("country_name", UNSET)

        def _parse_cover_image_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cover_image_url = _parse_cover_image_url(d.pop("cover_image_url", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_discord(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        discord = _parse_discord(d.pop("discord", UNSET))

        def _parse_facebook(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        facebook = _parse_facebook(d.pop("facebook", UNSET))

        id = d.pop("id", UNSET)

        is_respected = d.pop("is_respected", UNSET)

        join_request_sent = d.pop("join_request_sent", UNSET)

        motto = d.pop("motto", UNSET)

        name = d.pop("name", UNSET)

        points = d.pop("points", UNSET)

        public = d.pop("public", UNSET)

        def _parse_twitter(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        twitter = _parse_twitter(d.pop("twitter", UNSET))

        team_info_id_response = cls(
            avatar_url=avatar_url,
            can_delete_avatar=can_delete_avatar,
            captain=captain,
            country_code=country_code,
            country_name=country_name,
            cover_image_url=cover_image_url,
            description=description,
            discord=discord,
            facebook=facebook,
            id=id,
            is_respected=is_respected,
            join_request_sent=join_request_sent,
            motto=motto,
            name=name,
            points=points,
            public=public,
            twitter=twitter,
        )

        team_info_id_response.additional_properties = d
        return team_info_id_response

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
