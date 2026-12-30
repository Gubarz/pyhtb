from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ContentReviewSubmission")


@_attrs_define
class ContentReviewSubmission:
    """
    Attributes:
        stars (float | Unset): Star rating for the content.
        headline (str | Unset): Optional review headline.
        review (str | Unset): Optional review text.
        type_ (Any | Unset): Type of content being reviewed.
        id (Any | Unset): ID of the content being reviewed.
    """

    stars: float | Unset = UNSET
    headline: str | Unset = UNSET
    review: str | Unset = UNSET
    type_: Any | Unset = UNSET
    id: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stars = self.stars

        headline = self.headline

        review = self.review

        type_ = self.type_

        id = self.id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if stars is not UNSET:
            field_dict["stars"] = stars
        if headline is not UNSET:
            field_dict["headline"] = headline
        if review is not UNSET:
            field_dict["review"] = review
        if type_ is not UNSET:
            field_dict["type"] = type_
        if id is not UNSET:
            field_dict["id"] = id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        stars = d.pop("stars", UNSET)

        headline = d.pop("headline", UNSET)

        review = d.pop("review", UNSET)

        type_ = d.pop("type", UNSET)

        id = d.pop("id", UNSET)

        content_review_submission = cls(
            stars=stars,
            headline=headline,
            review=review,
            type_=type_,
            id=id,
        )

        content_review_submission.additional_properties = d
        return content_review_submission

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
