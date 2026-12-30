from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SourceSubscriptionCancelRequest")


@_attrs_define
class SourceSubscriptionCancelRequest:
    """Cancellation reason, secondary reasons, and feedback.

    Attributes:
        reason (Any | Unset):
        secondary_reasons (list[Any] | Unset):
        feedback (Any | Unset):
    """

    reason: Any | Unset = UNSET
    secondary_reasons: list[Any] | Unset = UNSET
    feedback: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reason = self.reason

        secondary_reasons: list[Any] | Unset = UNSET
        if not isinstance(self.secondary_reasons, Unset):
            secondary_reasons = self.secondary_reasons

        feedback = self.feedback

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if reason is not UNSET:
            field_dict["reason"] = reason
        if secondary_reasons is not UNSET:
            field_dict["secondaryReasons"] = secondary_reasons
        if feedback is not UNSET:
            field_dict["feedback"] = feedback

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        reason = d.pop("reason", UNSET)

        secondary_reasons = cast(list[Any], d.pop("secondaryReasons", UNSET))

        feedback = d.pop("feedback", UNSET)

        source_subscription_cancel_request = cls(
            reason=reason,
            secondary_reasons=secondary_reasons,
            feedback=feedback,
        )

        source_subscription_cancel_request.additional_properties = d
        return source_subscription_cancel_request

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
