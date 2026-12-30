from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UniversityInvitationsSourceResponseOriginalItemUser")


@_attrs_define
class UniversityInvitationsSourceResponseOriginalItemUser:
    """
    Attributes:
        id (Any | Unset):
        name (Any | Unset):
        avatar (Any | Unset):
        avatar_thumb (Any | Unset):
        rank_name (Any | Unset):
        rank_text (Any | Unset):
        country_name (Any | Unset):
        points (Any | Unset):
        rank (Any | Unset):
        ranking (Any | Unset):
    """

    id: Any | Unset = UNSET
    name: Any | Unset = UNSET
    avatar: Any | Unset = UNSET
    avatar_thumb: Any | Unset = UNSET
    rank_name: Any | Unset = UNSET
    rank_text: Any | Unset = UNSET
    country_name: Any | Unset = UNSET
    points: Any | Unset = UNSET
    rank: Any | Unset = UNSET
    ranking: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        avatar = self.avatar

        avatar_thumb = self.avatar_thumb

        rank_name = self.rank_name

        rank_text = self.rank_text

        country_name = self.country_name

        points = self.points

        rank = self.rank

        ranking = self.ranking

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if avatar is not UNSET:
            field_dict["avatar"] = avatar
        if avatar_thumb is not UNSET:
            field_dict["avatar_thumb"] = avatar_thumb
        if rank_name is not UNSET:
            field_dict["rank_name"] = rank_name
        if rank_text is not UNSET:
            field_dict["rank_text"] = rank_text
        if country_name is not UNSET:
            field_dict["country_name"] = country_name
        if points is not UNSET:
            field_dict["points"] = points
        if rank is not UNSET:
            field_dict["rank"] = rank
        if ranking is not UNSET:
            field_dict["ranking"] = ranking

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        avatar = d.pop("avatar", UNSET)

        avatar_thumb = d.pop("avatar_thumb", UNSET)

        rank_name = d.pop("rank_name", UNSET)

        rank_text = d.pop("rank_text", UNSET)

        country_name = d.pop("country_name", UNSET)

        points = d.pop("points", UNSET)

        rank = d.pop("rank", UNSET)

        ranking = d.pop("ranking", UNSET)

        university_invitations_source_response_original_item_user = cls(
            id=id,
            name=name,
            avatar=avatar,
            avatar_thumb=avatar_thumb,
            rank_name=rank_name,
            rank_text=rank_text,
            country_name=country_name,
            points=points,
            rank=rank,
            ranking=ranking,
        )

        university_invitations_source_response_original_item_user.additional_properties = d
        return university_invitations_source_response_original_item_user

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
