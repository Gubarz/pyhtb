from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UserChallengeSubmissionsSourceSubmissionChallengesItem")


@_attrs_define
class UserChallengeSubmissionsSourceSubmissionChallengesItem:
    """A submitted challenge.

    Attributes:
        avatar_url (None | str | Unset):
        category (str | Unset):
        difficulty (Any | Unset):
        name (Any | Unset):
        status (Any | Unset):
        type_ (Any | Unset):
    """

    avatar_url: None | str | Unset = UNSET
    category: str | Unset = UNSET
    difficulty: Any | Unset = UNSET
    name: Any | Unset = UNSET
    status: Any | Unset = UNSET
    type_: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        avatar_url: None | str | Unset
        if isinstance(self.avatar_url, Unset):
            avatar_url = UNSET
        else:
            avatar_url = self.avatar_url

        category = self.category

        difficulty = self.difficulty

        name = self.name

        status = self.status

        type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if avatar_url is not UNSET:
            field_dict["avatar_url"] = avatar_url
        if category is not UNSET:
            field_dict["category"] = category
        if difficulty is not UNSET:
            field_dict["difficulty"] = difficulty
        if name is not UNSET:
            field_dict["name"] = name
        if status is not UNSET:
            field_dict["status"] = status
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_avatar_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        avatar_url = _parse_avatar_url(d.pop("avatar_url", UNSET))

        category = d.pop("category", UNSET)

        difficulty = d.pop("difficulty", UNSET)

        name = d.pop("name", UNSET)

        status = d.pop("status", UNSET)

        type_ = d.pop("type", UNSET)

        user_challenge_submissions_source_submission_challenges_item = cls(
            avatar_url=avatar_url,
            category=category,
            difficulty=difficulty,
            name=name,
            status=status,
            type_=type_,
        )

        user_challenge_submissions_source_submission_challenges_item.additional_properties = d
        return user_challenge_submissions_source_submission_challenges_item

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
