from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SeasonReward")


@_attrs_define
class SeasonReward:
    """A seasonal reward.

    Attributes:
        id (int | Unset):
        name (str | Unset):
        order (int | Unset):
        reward_group_id (int | Unset):
    """

    id: int | Unset = UNSET
    name: str | Unset = UNSET
    order: int | Unset = UNSET
    reward_group_id: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        order = self.order

        reward_group_id = self.reward_group_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if order is not UNSET:
            field_dict["order"] = order
        if reward_group_id is not UNSET:
            field_dict["reward_group_id"] = reward_group_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        order = d.pop("order", UNSET)

        reward_group_id = d.pop("reward_group_id", UNSET)

        season_reward = cls(
            id=id,
            name=name,
            order=order,
            reward_group_id=reward_group_id,
        )

        season_reward.additional_properties = d
        return season_reward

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
