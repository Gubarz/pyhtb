from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PlatformFeedbackPublication")


@_attrs_define
class PlatformFeedbackPublication:
    """
    Attributes:
        headline (str | Unset): Optional feedback headline.
        review (str | Unset): Optional feedback text.
        rating (float | Unset): Feedback rating.
        publish (bool | Unset): Whether to share the feedback publicly.
    """

    headline: str | Unset = UNSET
    review: str | Unset = UNSET
    rating: float | Unset = UNSET
    publish: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        headline = self.headline

        review = self.review

        rating = self.rating

        publish = self.publish

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if headline is not UNSET:
            field_dict["headline"] = headline
        if review is not UNSET:
            field_dict["review"] = review
        if rating is not UNSET:
            field_dict["rating"] = rating
        if publish is not UNSET:
            field_dict["publish"] = publish

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        headline = d.pop("headline", UNSET)

        review = d.pop("review", UNSET)

        rating = d.pop("rating", UNSET)

        publish = d.pop("publish", UNSET)

        platform_feedback_publication = cls(
            headline=headline,
            review=review,
            rating=rating,
            publish=publish,
        )

        platform_feedback_publication.additional_properties = d
        return platform_feedback_publication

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
