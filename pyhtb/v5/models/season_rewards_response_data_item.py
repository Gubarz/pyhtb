from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.season_reward_type import SeasonRewardType


T = TypeVar("T", bound="SeasonRewardsResponseDataItem")


@_attrs_define
class SeasonRewardsResponseDataItem:
    """
    Attributes:
        reward_types (SeasonRewardType | Unset): A seasonal reward category and its reward groups.
    """

    reward_types: SeasonRewardType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reward_types: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reward_types, Unset):
            reward_types = self.reward_types.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if reward_types is not UNSET:
            field_dict["reward_types"] = reward_types

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.season_reward_type import SeasonRewardType

        d = dict(src_dict)
        _reward_types = d.pop("reward_types", UNSET)
        reward_types: SeasonRewardType | Unset
        if isinstance(_reward_types, Unset):
            reward_types = UNSET
        else:
            reward_types = SeasonRewardType.from_dict(_reward_types)

        season_rewards_response_data_item = cls(
            reward_types=reward_types,
        )

        season_rewards_response_data_item.additional_properties = d
        return season_rewards_response_data_item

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
