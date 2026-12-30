from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UserOwnReviewSourceResponse")


@_attrs_define
class UserOwnReviewSourceResponse:
    """User own review.

    Attributes:
        headline (Any | Unset):
        id (Any | Unset):
        review (Any | Unset):
        stars (Any | Unset):
    """

    headline: Any | Unset = UNSET
    id: Any | Unset = UNSET
    review: Any | Unset = UNSET
    stars: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        headline = self.headline

        id = self.id

        review = self.review

        stars = self.stars

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if headline is not UNSET:
            field_dict["headline"] = headline
        if id is not UNSET:
            field_dict["id"] = id
        if review is not UNSET:
            field_dict["review"] = review
        if stars is not UNSET:
            field_dict["stars"] = stars

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        headline = d.pop("headline", UNSET)

        id = d.pop("id", UNSET)

        review = d.pop("review", UNSET)

        stars = d.pop("stars", UNSET)

        user_own_review_source_response = cls(
            headline=headline,
            id=id,
            review=review,
            stars=stars,
        )

        user_own_review_source_response.additional_properties = d
        return user_own_review_source_response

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
