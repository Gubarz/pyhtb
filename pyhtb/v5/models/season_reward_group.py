from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.season_reward import SeasonReward


T = TypeVar("T", bound="SeasonRewardGroup")


@_attrs_define
class SeasonRewardGroup:
    """A seasonal reward group and its requirements.

    Attributes:
        description (None | str | Unset):
        flags_needed (int | Unset):
        id (int | Unset):
        name (str | Unset):
        order (int | Unset):
        rank_up_requirement (str | Unset):
        reward_type_id (int | Unset):
        rewards (list[SeasonReward] | Unset):
        subtitle (None | str | Unset):
    """

    description: None | str | Unset = UNSET
    flags_needed: int | Unset = UNSET
    id: int | Unset = UNSET
    name: str | Unset = UNSET
    order: int | Unset = UNSET
    rank_up_requirement: str | Unset = UNSET
    reward_type_id: int | Unset = UNSET
    rewards: list[SeasonReward] | Unset = UNSET
    subtitle: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        flags_needed = self.flags_needed

        id = self.id

        name = self.name

        order = self.order

        rank_up_requirement = self.rank_up_requirement

        reward_type_id = self.reward_type_id

        rewards: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rewards, Unset):
            rewards = []
            for rewards_item_data in self.rewards:
                rewards_item = rewards_item_data.to_dict()
                rewards.append(rewards_item)

        subtitle: None | str | Unset
        if isinstance(self.subtitle, Unset):
            subtitle = UNSET
        else:
            subtitle = self.subtitle

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if description is not UNSET:
            field_dict["description"] = description
        if flags_needed is not UNSET:
            field_dict["flags_needed"] = flags_needed
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if order is not UNSET:
            field_dict["order"] = order
        if rank_up_requirement is not UNSET:
            field_dict["rank_up_requirement"] = rank_up_requirement
        if reward_type_id is not UNSET:
            field_dict["reward_type_id"] = reward_type_id
        if rewards is not UNSET:
            field_dict["rewards"] = rewards
        if subtitle is not UNSET:
            field_dict["subtitle"] = subtitle

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.season_reward import SeasonReward

        d = dict(src_dict)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        flags_needed = d.pop("flags_needed", UNSET)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        order = d.pop("order", UNSET)

        rank_up_requirement = d.pop("rank_up_requirement", UNSET)

        reward_type_id = d.pop("reward_type_id", UNSET)

        _rewards = d.pop("rewards", UNSET)
        rewards: list[SeasonReward] | Unset = UNSET
        if _rewards is not UNSET:
            rewards = []
            for rewards_item_data in _rewards:
                rewards_item = SeasonReward.from_dict(rewards_item_data)

                rewards.append(rewards_item)

        def _parse_subtitle(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subtitle = _parse_subtitle(d.pop("subtitle", UNSET))

        season_reward_group = cls(
            description=description,
            flags_needed=flags_needed,
            id=id,
            name=name,
            order=order,
            rank_up_requirement=rank_up_requirement,
            reward_type_id=reward_type_id,
            rewards=rewards,
            subtitle=subtitle,
        )

        season_reward_group.additional_properties = d
        return season_reward_group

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
