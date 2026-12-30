from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.season_reward_card import SeasonRewardCard
    from ..models.season_reward_group import SeasonRewardGroup


T = TypeVar("T", bound="SeasonRewardType")


@_attrs_define
class SeasonRewardType:
    """A seasonal reward category and its reward groups.

    Attributes:
        description (str | Unset):
        groups (list[SeasonRewardGroup] | Unset):
        id (int | Unset):
        name (str | Unset):
        order (int | Unset):
        top_earns (list[SeasonRewardCard] | Unset):
    """

    description: str | Unset = UNSET
    groups: list[SeasonRewardGroup] | Unset = UNSET
    id: int | Unset = UNSET
    name: str | Unset = UNSET
    order: int | Unset = UNSET
    top_earns: list[SeasonRewardCard] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        groups: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.groups, Unset):
            groups = []
            for groups_item_data in self.groups:
                groups_item = groups_item_data.to_dict()
                groups.append(groups_item)

        id = self.id

        name = self.name

        order = self.order

        top_earns: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.top_earns, Unset):
            top_earns = []
            for top_earns_item_data in self.top_earns:
                top_earns_item = top_earns_item_data.to_dict()
                top_earns.append(top_earns_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if description is not UNSET:
            field_dict["description"] = description
        if groups is not UNSET:
            field_dict["groups"] = groups
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if order is not UNSET:
            field_dict["order"] = order
        if top_earns is not UNSET:
            field_dict["top_earns"] = top_earns

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.season_reward_card import SeasonRewardCard
        from ..models.season_reward_group import SeasonRewardGroup

        d = dict(src_dict)
        description = d.pop("description", UNSET)

        _groups = d.pop("groups", UNSET)
        groups: list[SeasonRewardGroup] | Unset = UNSET
        if _groups is not UNSET:
            groups = []
            for groups_item_data in _groups:
                groups_item = SeasonRewardGroup.from_dict(groups_item_data)

                groups.append(groups_item)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        order = d.pop("order", UNSET)

        _top_earns = d.pop("top_earns", UNSET)
        top_earns: list[SeasonRewardCard] | Unset = UNSET
        if _top_earns is not UNSET:
            top_earns = []
            for top_earns_item_data in _top_earns:
                top_earns_item = SeasonRewardCard.from_dict(top_earns_item_data)

                top_earns.append(top_earns_item)

        season_reward_type = cls(
            description=description,
            groups=groups,
            id=id,
            name=name,
            order=order,
            top_earns=top_earns,
        )

        season_reward_type.additional_properties = d
        return season_reward_type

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
