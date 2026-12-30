from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AccountXpEarnedPoint")


@_attrs_define
class AccountXpEarnedPoint:
    """An XP history entry.

    Attributes:
        start_at (Any | Unset): Start time for the entry.
        xp_earned (Any | Unset): XP earned during this interval.
    """

    start_at: Any | Unset = UNSET
    xp_earned: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        start_at = self.start_at

        xp_earned = self.xp_earned

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if start_at is not UNSET:
            field_dict["startAt"] = start_at
        if xp_earned is not UNSET:
            field_dict["xpEarned"] = xp_earned

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        start_at = d.pop("startAt", UNSET)

        xp_earned = d.pop("xpEarned", UNSET)

        account_xp_earned_point = cls(
            start_at=start_at,
            xp_earned=xp_earned,
        )

        account_xp_earned_point.additional_properties = d
        return account_xp_earned_point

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
