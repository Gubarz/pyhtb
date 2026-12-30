from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.season_play_info import SeasonPlayInfo
    from ..models.user_basic_info_with_respect import UserBasicInfoWithRespect


T = TypeVar("T", bound="SeasonActiveData")


@_attrs_define
class SeasonActiveData:
    """
    Attributes:
        active (bool | Unset):
        avatar (str | Unset):
        cocreators (list[None | UserBasicInfoWithRespect] | None | Unset):
        creator (list[None | UserBasicInfoWithRespect] | None | Unset):
        difficulty_text (str | Unset):
        id (int | Unset):
        info_status (None | str | Unset):
        ip (None | str | Unset):  Example: 10.10.10.10.
        is_owned_root (bool | Unset):
        is_owned_user (bool | Unset):
        is_released (bool | Unset):
        is_root_blood (bool | Unset):
        is_user_blood (bool | Unset):
        maker_id (int | Unset):
        name (str | Unset):
        os (str | Unset):
        play_info (SeasonPlayInfo | Unset): Schema definition for Play Info
        points (int | Unset):
        poweroff (int | Unset):
        production (bool | Unset):
        release (datetime.datetime | Unset):
        release_time (datetime.datetime | Unset):
        retired (bool | Unset):
        root_blood_points (int | Unset):
        root_own_points (int | Unset):
        root_points (int | Unset):
        static_points (int | Unset):
        unknown (bool | Unset):
        user_blood_points (int | Unset):
        user_own_points (int | Unset):
        user_points (int | Unset):
        content_id (str | Unset):
    """

    active: bool | Unset = UNSET
    avatar: str | Unset = UNSET
    cocreators: list[None | UserBasicInfoWithRespect] | None | Unset = UNSET
    creator: list[None | UserBasicInfoWithRespect] | None | Unset = UNSET
    difficulty_text: str | Unset = UNSET
    id: int | Unset = UNSET
    info_status: None | str | Unset = UNSET
    ip: None | str | Unset = UNSET
    is_owned_root: bool | Unset = UNSET
    is_owned_user: bool | Unset = UNSET
    is_released: bool | Unset = UNSET
    is_root_blood: bool | Unset = UNSET
    is_user_blood: bool | Unset = UNSET
    maker_id: int | Unset = UNSET
    name: str | Unset = UNSET
    os: str | Unset = UNSET
    play_info: SeasonPlayInfo | Unset = UNSET
    points: int | Unset = UNSET
    poweroff: int | Unset = UNSET
    production: bool | Unset = UNSET
    release: datetime.datetime | Unset = UNSET
    release_time: datetime.datetime | Unset = UNSET
    retired: bool | Unset = UNSET
    root_blood_points: int | Unset = UNSET
    root_own_points: int | Unset = UNSET
    root_points: int | Unset = UNSET
    static_points: int | Unset = UNSET
    unknown: bool | Unset = UNSET
    user_blood_points: int | Unset = UNSET
    user_own_points: int | Unset = UNSET
    user_points: int | Unset = UNSET
    content_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.user_basic_info_with_respect import UserBasicInfoWithRespect

        active = self.active

        avatar = self.avatar

        cocreators: list[dict[str, Any] | None] | None | Unset
        if isinstance(self.cocreators, Unset):
            cocreators = UNSET
        elif isinstance(self.cocreators, list):
            cocreators = []
            for (
                componentsschemas_user_basic_info_items_with_respect_type_0_item_data
            ) in self.cocreators:
                componentsschemas_user_basic_info_items_with_respect_type_0_item: (
                    dict[str, Any] | None
                )
                if isinstance(
                    componentsschemas_user_basic_info_items_with_respect_type_0_item_data,
                    UserBasicInfoWithRespect,
                ):
                    componentsschemas_user_basic_info_items_with_respect_type_0_item = componentsschemas_user_basic_info_items_with_respect_type_0_item_data.to_dict()
                else:
                    componentsschemas_user_basic_info_items_with_respect_type_0_item = componentsschemas_user_basic_info_items_with_respect_type_0_item_data
                cocreators.append(
                    componentsschemas_user_basic_info_items_with_respect_type_0_item
                )

        else:
            cocreators = self.cocreators

        creator: list[dict[str, Any] | None] | None | Unset
        if isinstance(self.creator, Unset):
            creator = UNSET
        elif isinstance(self.creator, list):
            creator = []
            for (
                componentsschemas_user_basic_info_items_with_respect_type_0_item_data
            ) in self.creator:
                componentsschemas_user_basic_info_items_with_respect_type_0_item: (
                    dict[str, Any] | None
                )
                if isinstance(
                    componentsschemas_user_basic_info_items_with_respect_type_0_item_data,
                    UserBasicInfoWithRespect,
                ):
                    componentsschemas_user_basic_info_items_with_respect_type_0_item = componentsschemas_user_basic_info_items_with_respect_type_0_item_data.to_dict()
                else:
                    componentsschemas_user_basic_info_items_with_respect_type_0_item = componentsschemas_user_basic_info_items_with_respect_type_0_item_data
                creator.append(
                    componentsschemas_user_basic_info_items_with_respect_type_0_item
                )

        else:
            creator = self.creator

        difficulty_text = self.difficulty_text

        id = self.id

        info_status: None | str | Unset
        if isinstance(self.info_status, Unset):
            info_status = UNSET
        else:
            info_status = self.info_status

        ip: None | str | Unset
        if isinstance(self.ip, Unset):
            ip = UNSET
        else:
            ip = self.ip

        is_owned_root = self.is_owned_root

        is_owned_user = self.is_owned_user

        is_released = self.is_released

        is_root_blood = self.is_root_blood

        is_user_blood = self.is_user_blood

        maker_id = self.maker_id

        name = self.name

        os = self.os

        play_info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.play_info, Unset):
            play_info = self.play_info.to_dict()

        points = self.points

        poweroff = self.poweroff

        production = self.production

        release: str | Unset = UNSET
        if not isinstance(self.release, Unset):
            release = self.release.isoformat()

        release_time: str | Unset = UNSET
        if not isinstance(self.release_time, Unset):
            release_time = self.release_time.isoformat()

        retired = self.retired

        root_blood_points = self.root_blood_points

        root_own_points = self.root_own_points

        root_points = self.root_points

        static_points = self.static_points

        unknown = self.unknown

        user_blood_points = self.user_blood_points

        user_own_points = self.user_own_points

        user_points = self.user_points

        content_id = self.content_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if active is not UNSET:
            field_dict["active"] = active
        if avatar is not UNSET:
            field_dict["avatar"] = avatar
        if cocreators is not UNSET:
            field_dict["cocreators"] = cocreators
        if creator is not UNSET:
            field_dict["creator"] = creator
        if difficulty_text is not UNSET:
            field_dict["difficulty_text"] = difficulty_text
        if id is not UNSET:
            field_dict["id"] = id
        if info_status is not UNSET:
            field_dict["info_status"] = info_status
        if ip is not UNSET:
            field_dict["ip"] = ip
        if is_owned_root is not UNSET:
            field_dict["is_owned_root"] = is_owned_root
        if is_owned_user is not UNSET:
            field_dict["is_owned_user"] = is_owned_user
        if is_released is not UNSET:
            field_dict["is_released"] = is_released
        if is_root_blood is not UNSET:
            field_dict["is_root_blood"] = is_root_blood
        if is_user_blood is not UNSET:
            field_dict["is_user_blood"] = is_user_blood
        if maker_id is not UNSET:
            field_dict["maker_id"] = maker_id
        if name is not UNSET:
            field_dict["name"] = name
        if os is not UNSET:
            field_dict["os"] = os
        if play_info is not UNSET:
            field_dict["play_info"] = play_info
        if points is not UNSET:
            field_dict["points"] = points
        if poweroff is not UNSET:
            field_dict["poweroff"] = poweroff
        if production is not UNSET:
            field_dict["production"] = production
        if release is not UNSET:
            field_dict["release"] = release
        if release_time is not UNSET:
            field_dict["release_time"] = release_time
        if retired is not UNSET:
            field_dict["retired"] = retired
        if root_blood_points is not UNSET:
            field_dict["root_blood_points"] = root_blood_points
        if root_own_points is not UNSET:
            field_dict["root_own_points"] = root_own_points
        if root_points is not UNSET:
            field_dict["root_points"] = root_points
        if static_points is not UNSET:
            field_dict["static_points"] = static_points
        if unknown is not UNSET:
            field_dict["unknown"] = unknown
        if user_blood_points is not UNSET:
            field_dict["user_blood_points"] = user_blood_points
        if user_own_points is not UNSET:
            field_dict["user_own_points"] = user_own_points
        if user_points is not UNSET:
            field_dict["user_points"] = user_points
        if content_id is not UNSET:
            field_dict["content_id"] = content_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.season_play_info import SeasonPlayInfo
        from ..models.user_basic_info_with_respect import UserBasicInfoWithRespect

        d = dict(src_dict)
        active = d.pop("active", UNSET)

        avatar = d.pop("avatar", UNSET)

        def _parse_cocreators(
            data: object,
        ) -> list[None | UserBasicInfoWithRespect] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                componentsschemas_user_basic_info_items_with_respect_type_0 = []
                _componentsschemas_user_basic_info_items_with_respect_type_0 = data
                for componentsschemas_user_basic_info_items_with_respect_type_0_item_data in _componentsschemas_user_basic_info_items_with_respect_type_0:

                    def _parse_componentsschemas_user_basic_info_items_with_respect_type_0_item(
                        data: object,
                    ) -> None | UserBasicInfoWithRespect:
                        if data is None:
                            return data
                        try:
                            if not isinstance(data, dict):
                                raise TypeError()
                            componentsschemas_user_basic_info_with_respect_type_0 = (
                                UserBasicInfoWithRespect.from_dict(data)
                            )

                            return componentsschemas_user_basic_info_with_respect_type_0
                        except (TypeError, ValueError, AttributeError, KeyError):
                            pass
                        return cast(None | UserBasicInfoWithRespect, data)

                    componentsschemas_user_basic_info_items_with_respect_type_0_item = _parse_componentsschemas_user_basic_info_items_with_respect_type_0_item(
                        componentsschemas_user_basic_info_items_with_respect_type_0_item_data
                    )

                    componentsschemas_user_basic_info_items_with_respect_type_0.append(
                        componentsschemas_user_basic_info_items_with_respect_type_0_item
                    )

                return componentsschemas_user_basic_info_items_with_respect_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[None | UserBasicInfoWithRespect] | None | Unset, data)

        cocreators = _parse_cocreators(d.pop("cocreators", UNSET))

        def _parse_creator(
            data: object,
        ) -> list[None | UserBasicInfoWithRespect] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                componentsschemas_user_basic_info_items_with_respect_type_0 = []
                _componentsschemas_user_basic_info_items_with_respect_type_0 = data
                for componentsschemas_user_basic_info_items_with_respect_type_0_item_data in _componentsschemas_user_basic_info_items_with_respect_type_0:

                    def _parse_componentsschemas_user_basic_info_items_with_respect_type_0_item(
                        data: object,
                    ) -> None | UserBasicInfoWithRespect:
                        if data is None:
                            return data
                        try:
                            if not isinstance(data, dict):
                                raise TypeError()
                            componentsschemas_user_basic_info_with_respect_type_0 = (
                                UserBasicInfoWithRespect.from_dict(data)
                            )

                            return componentsschemas_user_basic_info_with_respect_type_0
                        except (TypeError, ValueError, AttributeError, KeyError):
                            pass
                        return cast(None | UserBasicInfoWithRespect, data)

                    componentsschemas_user_basic_info_items_with_respect_type_0_item = _parse_componentsschemas_user_basic_info_items_with_respect_type_0_item(
                        componentsschemas_user_basic_info_items_with_respect_type_0_item_data
                    )

                    componentsschemas_user_basic_info_items_with_respect_type_0.append(
                        componentsschemas_user_basic_info_items_with_respect_type_0_item
                    )

                return componentsschemas_user_basic_info_items_with_respect_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[None | UserBasicInfoWithRespect] | None | Unset, data)

        creator = _parse_creator(d.pop("creator", UNSET))

        difficulty_text = d.pop("difficulty_text", UNSET)

        id = d.pop("id", UNSET)

        def _parse_info_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        info_status = _parse_info_status(d.pop("info_status", UNSET))

        def _parse_ip(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ip = _parse_ip(d.pop("ip", UNSET))

        is_owned_root = d.pop("is_owned_root", UNSET)

        is_owned_user = d.pop("is_owned_user", UNSET)

        is_released = d.pop("is_released", UNSET)

        is_root_blood = d.pop("is_root_blood", UNSET)

        is_user_blood = d.pop("is_user_blood", UNSET)

        maker_id = d.pop("maker_id", UNSET)

        name = d.pop("name", UNSET)

        os = d.pop("os", UNSET)

        _play_info = d.pop("play_info", UNSET)
        play_info: SeasonPlayInfo | Unset
        if isinstance(_play_info, Unset):
            play_info = UNSET
        else:
            play_info = SeasonPlayInfo.from_dict(_play_info)

        points = d.pop("points", UNSET)

        poweroff = d.pop("poweroff", UNSET)

        production = d.pop("production", UNSET)

        _release = d.pop("release", UNSET)
        release: datetime.datetime | Unset
        if isinstance(_release, Unset):
            release = UNSET
        else:
            release = datetime.datetime.fromisoformat(_release)

        _release_time = d.pop("release_time", UNSET)
        release_time: datetime.datetime | Unset
        if isinstance(_release_time, Unset):
            release_time = UNSET
        else:
            release_time = datetime.datetime.fromisoformat(_release_time)

        retired = d.pop("retired", UNSET)

        root_blood_points = d.pop("root_blood_points", UNSET)

        root_own_points = d.pop("root_own_points", UNSET)

        root_points = d.pop("root_points", UNSET)

        static_points = d.pop("static_points", UNSET)

        unknown = d.pop("unknown", UNSET)

        user_blood_points = d.pop("user_blood_points", UNSET)

        user_own_points = d.pop("user_own_points", UNSET)

        user_points = d.pop("user_points", UNSET)

        content_id = d.pop("content_id", UNSET)

        season_active_data = cls(
            active=active,
            avatar=avatar,
            cocreators=cocreators,
            creator=creator,
            difficulty_text=difficulty_text,
            id=id,
            info_status=info_status,
            ip=ip,
            is_owned_root=is_owned_root,
            is_owned_user=is_owned_user,
            is_released=is_released,
            is_root_blood=is_root_blood,
            is_user_blood=is_user_blood,
            maker_id=maker_id,
            name=name,
            os=os,
            play_info=play_info,
            points=points,
            poweroff=poweroff,
            production=production,
            release=release,
            release_time=release_time,
            retired=retired,
            root_blood_points=root_blood_points,
            root_own_points=root_own_points,
            root_points=root_points,
            static_points=static_points,
            unknown=unknown,
            user_blood_points=user_blood_points,
            user_own_points=user_own_points,
            user_points=user_points,
            content_id=content_id,
        )

        season_active_data.additional_properties = d
        return season_active_data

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
