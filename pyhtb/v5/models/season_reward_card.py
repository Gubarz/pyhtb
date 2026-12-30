from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.season_reward_card_rewards_item import SeasonRewardCardRewardsItem


T = TypeVar("T", bound="SeasonRewardCard")


@_attrs_define
class SeasonRewardCard:
    """Rewards for top-ranked participants.

    Attributes:
        id (Any | Unset):
        name (Any | Unset):
        description (Any | Unset):
        rewards (list[SeasonRewardCardRewardsItem] | Unset):
    """

    id: Any | Unset = UNSET
    name: Any | Unset = UNSET
    description: Any | Unset = UNSET
    rewards: list[SeasonRewardCardRewardsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        description = self.description

        rewards: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rewards, Unset):
            rewards = []
            for rewards_item_data in self.rewards:
                rewards_item = rewards_item_data.to_dict()
                rewards.append(rewards_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if rewards is not UNSET:
            field_dict["rewards"] = rewards

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.season_reward_card_rewards_item import SeasonRewardCardRewardsItem

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        _rewards = d.pop("rewards", UNSET)
        rewards: list[SeasonRewardCardRewardsItem] | Unset = UNSET
        if _rewards is not UNSET:
            rewards = []
            for rewards_item_data in _rewards:
                rewards_item = SeasonRewardCardRewardsItem.from_dict(rewards_item_data)

                rewards.append(rewards_item)

        season_reward_card = cls(
            id=id,
            name=name,
            description=description,
            rewards=rewards,
        )

        season_reward_card.additional_properties = d
        return season_reward_card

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
