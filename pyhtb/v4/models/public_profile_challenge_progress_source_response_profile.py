from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.public_profile_challenge_progress_source_response_profile_challenge_categories_item import (
        PublicProfileChallengeProgressSourceResponseProfileChallengeCategoriesItem,
    )
    from ..models.public_profile_challenge_progress_source_response_profile_challenge_difficulties_item import (
        PublicProfileChallengeProgressSourceResponseProfileChallengeDifficultiesItem,
    )
    from ..models.public_profile_challenge_progress_source_response_profile_challenge_owns import (
        PublicProfileChallengeProgressSourceResponseProfileChallengeOwns,
    )


T = TypeVar("T", bound="PublicProfileChallengeProgressSourceResponseProfile")


@_attrs_define
class PublicProfileChallengeProgressSourceResponseProfile:
    """
    Attributes:
        challenge_categories (list[PublicProfileChallengeProgressSourceResponseProfileChallengeCategoriesItem] | Unset):
        challenge_difficulties (list[PublicProfileChallengeProgressSourceResponseProfileChallengeDifficultiesItem] |
            Unset):
        challenge_owns (PublicProfileChallengeProgressSourceResponseProfileChallengeOwns | Unset):
        solved_tasks (int | Unset):
        total_bloods (int | Unset):
    """

    challenge_categories: (
        list[PublicProfileChallengeProgressSourceResponseProfileChallengeCategoriesItem]
        | Unset
    ) = UNSET
    challenge_difficulties: (
        list[
            PublicProfileChallengeProgressSourceResponseProfileChallengeDifficultiesItem
        ]
        | Unset
    ) = UNSET
    challenge_owns: (
        PublicProfileChallengeProgressSourceResponseProfileChallengeOwns | Unset
    ) = UNSET
    solved_tasks: int | Unset = UNSET
    total_bloods: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        challenge_categories: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.challenge_categories, Unset):
            challenge_categories = []
            for challenge_categories_item_data in self.challenge_categories:
                challenge_categories_item = challenge_categories_item_data.to_dict()
                challenge_categories.append(challenge_categories_item)

        challenge_difficulties: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.challenge_difficulties, Unset):
            challenge_difficulties = []
            for challenge_difficulties_item_data in self.challenge_difficulties:
                challenge_difficulties_item = challenge_difficulties_item_data.to_dict()
                challenge_difficulties.append(challenge_difficulties_item)

        challenge_owns: dict[str, Any] | Unset = UNSET
        if not isinstance(self.challenge_owns, Unset):
            challenge_owns = self.challenge_owns.to_dict()

        solved_tasks = self.solved_tasks

        total_bloods = self.total_bloods

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if challenge_categories is not UNSET:
            field_dict["challenge_categories"] = challenge_categories
        if challenge_difficulties is not UNSET:
            field_dict["challenge_difficulties"] = challenge_difficulties
        if challenge_owns is not UNSET:
            field_dict["challenge_owns"] = challenge_owns
        if solved_tasks is not UNSET:
            field_dict["solved_tasks"] = solved_tasks
        if total_bloods is not UNSET:
            field_dict["total_bloods"] = total_bloods

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.public_profile_challenge_progress_source_response_profile_challenge_categories_item import (
            PublicProfileChallengeProgressSourceResponseProfileChallengeCategoriesItem,
        )
        from ..models.public_profile_challenge_progress_source_response_profile_challenge_difficulties_item import (
            PublicProfileChallengeProgressSourceResponseProfileChallengeDifficultiesItem,
        )
        from ..models.public_profile_challenge_progress_source_response_profile_challenge_owns import (
            PublicProfileChallengeProgressSourceResponseProfileChallengeOwns,
        )

        d = dict(src_dict)
        _challenge_categories = d.pop("challenge_categories", UNSET)
        challenge_categories: (
            list[
                PublicProfileChallengeProgressSourceResponseProfileChallengeCategoriesItem
            ]
            | Unset
        ) = UNSET
        if _challenge_categories is not UNSET:
            challenge_categories = []
            for challenge_categories_item_data in _challenge_categories:
                challenge_categories_item = PublicProfileChallengeProgressSourceResponseProfileChallengeCategoriesItem.from_dict(
                    challenge_categories_item_data
                )

                challenge_categories.append(challenge_categories_item)

        _challenge_difficulties = d.pop("challenge_difficulties", UNSET)
        challenge_difficulties: (
            list[
                PublicProfileChallengeProgressSourceResponseProfileChallengeDifficultiesItem
            ]
            | Unset
        ) = UNSET
        if _challenge_difficulties is not UNSET:
            challenge_difficulties = []
            for challenge_difficulties_item_data in _challenge_difficulties:
                challenge_difficulties_item = PublicProfileChallengeProgressSourceResponseProfileChallengeDifficultiesItem.from_dict(
                    challenge_difficulties_item_data
                )

                challenge_difficulties.append(challenge_difficulties_item)

        _challenge_owns = d.pop("challenge_owns", UNSET)
        challenge_owns: (
            PublicProfileChallengeProgressSourceResponseProfileChallengeOwns | Unset
        )
        if isinstance(_challenge_owns, Unset):
            challenge_owns = UNSET
        else:
            challenge_owns = PublicProfileChallengeProgressSourceResponseProfileChallengeOwns.from_dict(
                _challenge_owns
            )

        solved_tasks = d.pop("solved_tasks", UNSET)

        total_bloods = d.pop("total_bloods", UNSET)

        public_profile_challenge_progress_source_response_profile = cls(
            challenge_categories=challenge_categories,
            challenge_difficulties=challenge_difficulties,
            challenge_owns=challenge_owns,
            solved_tasks=solved_tasks,
            total_bloods=total_bloods,
        )

        public_profile_challenge_progress_source_response_profile.additional_properties = d
        return public_profile_challenge_progress_source_response_profile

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
