from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.user_challenge_submissions_source_submission_challenges_item import (
        UserChallengeSubmissionsSourceSubmissionChallengesItem,
    )


T = TypeVar("T", bound="UserChallengeSubmissionsSourceResponse")


@_attrs_define
class UserChallengeSubmissionsSourceResponse:
    """User challenge submissions.

    Attributes:
        submission_challenges (list[UserChallengeSubmissionsSourceSubmissionChallengesItem] | Unset):
    """

    submission_challenges: (
        list[UserChallengeSubmissionsSourceSubmissionChallengesItem] | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        submission_challenges: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.submission_challenges, Unset):
            submission_challenges = []
            for submission_challenges_item_data in self.submission_challenges:
                submission_challenges_item = submission_challenges_item_data.to_dict()
                submission_challenges.append(submission_challenges_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if submission_challenges is not UNSET:
            field_dict["submission_challenges"] = submission_challenges

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.user_challenge_submissions_source_submission_challenges_item import (
            UserChallengeSubmissionsSourceSubmissionChallengesItem,
        )

        d = dict(src_dict)
        _submission_challenges = d.pop("submission_challenges", UNSET)
        submission_challenges: (
            list[UserChallengeSubmissionsSourceSubmissionChallengesItem] | Unset
        ) = UNSET
        if _submission_challenges is not UNSET:
            submission_challenges = []
            for submission_challenges_item_data in _submission_challenges:
                submission_challenges_item = (
                    UserChallengeSubmissionsSourceSubmissionChallengesItem.from_dict(
                        submission_challenges_item_data
                    )
                )

                submission_challenges.append(submission_challenges_item)

        user_challenge_submissions_source_response = cls(
            submission_challenges=submission_challenges,
        )

        user_challenge_submissions_source_response.additional_properties = d
        return user_challenge_submissions_source_response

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
