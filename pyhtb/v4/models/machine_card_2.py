from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.difficulty_chart_type_1 import DifficultyChartType1


T = TypeVar("T", bound="MachineCard2")


@_attrs_define
class MachineCard2:
    """Schema definition for Machine Card

    Attributes:
        auth_user_in_root_owns (bool | Unset):
        auth_user_in_user_owns (bool | Unset):
        avatar (str | Unset):  Example: /storage/avatars/a2c2bd7b4e98ff8b782ed590896305a1.png.
        difficulty_text (str | Unset):  Example: Medium.
        feedback_for_chart (DifficultyChartType1 | list[Any] | Unset):
        id (int | Unset):  Example: 601.
        name (str | Unset):  Example: SolarLab.
        os (str | Unset):  Example: Windows.
        points (int | Unset):  Example: 30.
        release (datetime.datetime | Unset):  Example: 2024-05-11T16:00:00.000000Z.
        retired (int | Unset):
        retired_date (datetime.datetime | None | Unset):  Example: 2020-04-04T15:01:00.000000Z.
        root_owns_count (int | Unset):  Example: 3347.
        stars (float | Unset):  Example: 4.5.
        type_card (str | Unset):  Example: seasonal.
        user_owns_count (int | Unset):  Example: 4128.
    """

    auth_user_in_root_owns: bool | Unset = UNSET
    auth_user_in_user_owns: bool | Unset = UNSET
    avatar: str | Unset = UNSET
    difficulty_text: str | Unset = UNSET
    feedback_for_chart: DifficultyChartType1 | list[Any] | Unset = UNSET
    id: int | Unset = UNSET
    name: str | Unset = UNSET
    os: str | Unset = UNSET
    points: int | Unset = UNSET
    release: datetime.datetime | Unset = UNSET
    retired: int | Unset = UNSET
    retired_date: datetime.datetime | None | Unset = UNSET
    root_owns_count: int | Unset = UNSET
    stars: float | Unset = UNSET
    type_card: str | Unset = UNSET
    user_owns_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        auth_user_in_root_owns = self.auth_user_in_root_owns

        auth_user_in_user_owns = self.auth_user_in_user_owns

        avatar = self.avatar

        difficulty_text = self.difficulty_text

        feedback_for_chart: dict[str, Any] | list[Any] | Unset
        if isinstance(self.feedback_for_chart, Unset):
            feedback_for_chart = UNSET
        elif isinstance(self.feedback_for_chart, list):
            feedback_for_chart = self.feedback_for_chart

        else:
            feedback_for_chart = self.feedback_for_chart.to_dict()

        id = self.id

        name = self.name

        os = self.os

        points = self.points

        release: str | Unset = UNSET
        if not isinstance(self.release, Unset):
            release = self.release.isoformat()

        retired = self.retired

        retired_date: None | str | Unset
        if isinstance(self.retired_date, Unset):
            retired_date = UNSET
        elif isinstance(self.retired_date, datetime.datetime):
            retired_date = self.retired_date.isoformat()
        else:
            retired_date = self.retired_date

        root_owns_count = self.root_owns_count

        stars = self.stars

        type_card = self.type_card

        user_owns_count = self.user_owns_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if auth_user_in_root_owns is not UNSET:
            field_dict["authUserInRootOwns"] = auth_user_in_root_owns
        if auth_user_in_user_owns is not UNSET:
            field_dict["authUserInUserOwns"] = auth_user_in_user_owns
        if avatar is not UNSET:
            field_dict["avatar"] = avatar
        if difficulty_text is not UNSET:
            field_dict["difficultyText"] = difficulty_text
        if feedback_for_chart is not UNSET:
            field_dict["feedbackForChart"] = feedback_for_chart
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if os is not UNSET:
            field_dict["os"] = os
        if points is not UNSET:
            field_dict["points"] = points
        if release is not UNSET:
            field_dict["release"] = release
        if retired is not UNSET:
            field_dict["retired"] = retired
        if retired_date is not UNSET:
            field_dict["retired_date"] = retired_date
        if root_owns_count is not UNSET:
            field_dict["root_owns_count"] = root_owns_count
        if stars is not UNSET:
            field_dict["stars"] = stars
        if type_card is not UNSET:
            field_dict["typeCard"] = type_card
        if user_owns_count is not UNSET:
            field_dict["user_owns_count"] = user_owns_count

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.difficulty_chart_type_1 import DifficultyChartType1

        d = dict(src_dict)
        auth_user_in_root_owns = d.pop("authUserInRootOwns", UNSET)

        auth_user_in_user_owns = d.pop("authUserInUserOwns", UNSET)

        avatar = d.pop("avatar", UNSET)

        difficulty_text = d.pop("difficultyText", UNSET)

        def _parse_feedback_for_chart(
            data: object,
        ) -> DifficultyChartType1 | list[Any] | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                componentsschemas_difficulty_chart_type_0 = cast(list[Any], data)

                return componentsschemas_difficulty_chart_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_difficulty_chart_type_1 = DifficultyChartType1.from_dict(
                data
            )

            return componentsschemas_difficulty_chart_type_1

        feedback_for_chart = _parse_feedback_for_chart(d.pop("feedbackForChart", UNSET))

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        os = d.pop("os", UNSET)

        points = d.pop("points", UNSET)

        _release = d.pop("release", UNSET)
        release: datetime.datetime | Unset
        if isinstance(_release, Unset):
            release = UNSET
        else:
            release = datetime.datetime.fromisoformat(_release)

        retired = d.pop("retired", UNSET)

        def _parse_retired_date(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                retired_date_type_0 = datetime.datetime.fromisoformat(data)

                return retired_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        retired_date = _parse_retired_date(d.pop("retired_date", UNSET))

        root_owns_count = d.pop("root_owns_count", UNSET)

        stars = d.pop("stars", UNSET)

        type_card = d.pop("typeCard", UNSET)

        user_owns_count = d.pop("user_owns_count", UNSET)

        machine_card_2 = cls(
            auth_user_in_root_owns=auth_user_in_root_owns,
            auth_user_in_user_owns=auth_user_in_user_owns,
            avatar=avatar,
            difficulty_text=difficulty_text,
            feedback_for_chart=feedback_for_chart,
            id=id,
            name=name,
            os=os,
            points=points,
            release=release,
            retired=retired,
            retired_date=retired_date,
            root_owns_count=root_owns_count,
            stars=stars,
            type_card=type_card,
            user_owns_count=user_owns_count,
        )

        machine_card_2.additional_properties = d
        return machine_card_2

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
