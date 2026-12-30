from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ChallengeSubmission")


@_attrs_define
class ChallengeSubmission:
    """
    Attributes:
        name (str | Unset): Name of the submitted content.
        description (str | Unset): Description of the submitted content.
        type_ (str | Unset): Submission type, in uppercase.
        category (str | Unset): The selected category name, not the category object or ID.
        difficulty (str | Unset): The selected difficulty name, not the option object.
        download_link (str | Unset): Download URL for the submitted content.
        writeup_link (str | Unset): URL for the accompanying writeup.
        accept_terms (bool | Unset): Whether the submitter accepts the submission terms.
        flag (str | Unset): Flag for the submitted challenge.
    """

    name: str | Unset = UNSET
    description: str | Unset = UNSET
    type_: str | Unset = UNSET
    category: str | Unset = UNSET
    difficulty: str | Unset = UNSET
    download_link: str | Unset = UNSET
    writeup_link: str | Unset = UNSET
    accept_terms: bool | Unset = UNSET
    flag: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        type_ = self.type_

        category = self.category

        difficulty = self.difficulty

        download_link = self.download_link

        writeup_link = self.writeup_link

        accept_terms = self.accept_terms

        flag = self.flag

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if type_ is not UNSET:
            field_dict["type"] = type_
        if category is not UNSET:
            field_dict["category"] = category
        if difficulty is not UNSET:
            field_dict["difficulty"] = difficulty
        if download_link is not UNSET:
            field_dict["download_link"] = download_link
        if writeup_link is not UNSET:
            field_dict["writeup_link"] = writeup_link
        if accept_terms is not UNSET:
            field_dict["accept_terms"] = accept_terms
        if flag is not UNSET:
            field_dict["flag"] = flag

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        type_ = d.pop("type", UNSET)

        category = d.pop("category", UNSET)

        difficulty = d.pop("difficulty", UNSET)

        download_link = d.pop("download_link", UNSET)

        writeup_link = d.pop("writeup_link", UNSET)

        accept_terms = d.pop("accept_terms", UNSET)

        flag = d.pop("flag", UNSET)

        challenge_submission = cls(
            name=name,
            description=description,
            type_=type_,
            category=category,
            difficulty=difficulty,
            download_link=download_link,
            writeup_link=writeup_link,
            accept_terms=accept_terms,
            flag=flag,
        )

        challenge_submission.additional_properties = d
        return challenge_submission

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
