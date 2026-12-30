from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MyUniversitySourceResponseDataType1")


@_attrs_define
class MyUniversitySourceResponseDataType1:
    """
    Attributes:
        id (Any | Unset):
        name (Any | Unset):
        logo_url (Any | Unset):
        country (Any | Unset):
        rank (Any | Unset):
        users_count (Any | Unset):
        root_owns_count (Any | Unset):
    """

    id: Any | Unset = UNSET
    name: Any | Unset = UNSET
    logo_url: Any | Unset = UNSET
    country: Any | Unset = UNSET
    rank: Any | Unset = UNSET
    users_count: Any | Unset = UNSET
    root_owns_count: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        logo_url = self.logo_url

        country = self.country

        rank = self.rank

        users_count = self.users_count

        root_owns_count = self.root_owns_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if logo_url is not UNSET:
            field_dict["logo_url"] = logo_url
        if country is not UNSET:
            field_dict["country"] = country
        if rank is not UNSET:
            field_dict["rank"] = rank
        if users_count is not UNSET:
            field_dict["users_count"] = users_count
        if root_owns_count is not UNSET:
            field_dict["root_owns_count"] = root_owns_count

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        logo_url = d.pop("logo_url", UNSET)

        country = d.pop("country", UNSET)

        rank = d.pop("rank", UNSET)

        users_count = d.pop("users_count", UNSET)

        root_owns_count = d.pop("root_owns_count", UNSET)

        my_university_source_response_data_type_1 = cls(
            id=id,
            name=name,
            logo_url=logo_url,
            country=country,
            rank=rank,
            users_count=users_count,
            root_owns_count=root_owns_count,
        )

        my_university_source_response_data_type_1.additional_properties = d
        return my_university_source_response_data_type_1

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
