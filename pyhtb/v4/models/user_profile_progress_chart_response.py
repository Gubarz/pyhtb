from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.user_profile_progress_chart_data import UserProfileProgressChartData


T = TypeVar("T", bound="UserProfileProgressChartResponse")


@_attrs_define
class UserProfileProgressChartResponse:
    """User profile progress-chart response.

    Attributes:
        chart_data (UserProfileProgressChartData | Unset): Data series used by the user profile progress chart.
    """

    chart_data: UserProfileProgressChartData | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        chart_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.chart_data, Unset):
            chart_data = self.chart_data.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if chart_data is not UNSET:
            field_dict["chart_data"] = chart_data

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.user_profile_progress_chart_data import (
            UserProfileProgressChartData,
        )

        d = dict(src_dict)
        _chart_data = d.pop("chart_data", UNSET)
        chart_data: UserProfileProgressChartData | Unset
        if isinstance(_chart_data, Unset):
            chart_data = UNSET
        else:
            chart_data = UserProfileProgressChartData.from_dict(_chart_data)

        user_profile_progress_chart_response = cls(
            chart_data=chart_data,
        )

        user_profile_progress_chart_response.additional_properties = d
        return user_profile_progress_chart_response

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
