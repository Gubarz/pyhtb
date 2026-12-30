from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.public_profile_source_response_profile_team import (
        PublicProfileSourceResponseProfileTeam,
    )
    from ..models.public_profile_source_response_profile_university_type_0 import (
        PublicProfileSourceResponseProfileUniversityType0,
    )


T = TypeVar("T", bound="PublicProfileSourceResponseProfile")


@_attrs_define
class PublicProfileSourceResponseProfile:
    """
    Attributes:
        account_id (str | Unset):
        avatar (str | Unset):
        challenge_bloods (int | Unset):
        country_code (str | Unset):
        country_name (str | Unset):
        current_rank_progress (int | Unset):
        followed_by_count (int | Unset):
        github (str | Unset):
        id (int | Unset):
        joined_date (str | Unset):
        linkedin (None | str | Unset):
        name (str | Unset):
        next_rank (str | Unset):
        next_rank_points (float | Unset):
        points (int | Unset):
        rank (str | Unset):
        rank_id (int | Unset):
        rank_ownership (float | Unset):
        rank_requirement (int | Unset):
        ranking (int | Unset):
        respects (int | Unset):
        sso_id (bool | Unset):
        system_bloods (int | Unset):
        system_owns (int | Unset):
        team (PublicProfileSourceResponseProfileTeam | Unset):
        timezone (str | Unset):
        twitter (None | str | Unset):
        university (None | PublicProfileSourceResponseProfileUniversityType0 | Unset):
        university_name (None | str | Unset):
        user_bloods (int | Unset):
        user_follows (int | Unset):
        user_owns (int | Unset):
        user_respects (int | Unset):
    """

    account_id: str | Unset = UNSET
    avatar: str | Unset = UNSET
    challenge_bloods: int | Unset = UNSET
    country_code: str | Unset = UNSET
    country_name: str | Unset = UNSET
    current_rank_progress: int | Unset = UNSET
    followed_by_count: int | Unset = UNSET
    github: str | Unset = UNSET
    id: int | Unset = UNSET
    joined_date: str | Unset = UNSET
    linkedin: None | str | Unset = UNSET
    name: str | Unset = UNSET
    next_rank: str | Unset = UNSET
    next_rank_points: float | Unset = UNSET
    points: int | Unset = UNSET
    rank: str | Unset = UNSET
    rank_id: int | Unset = UNSET
    rank_ownership: float | Unset = UNSET
    rank_requirement: int | Unset = UNSET
    ranking: int | Unset = UNSET
    respects: int | Unset = UNSET
    sso_id: bool | Unset = UNSET
    system_bloods: int | Unset = UNSET
    system_owns: int | Unset = UNSET
    team: PublicProfileSourceResponseProfileTeam | Unset = UNSET
    timezone: str | Unset = UNSET
    twitter: None | str | Unset = UNSET
    university: None | PublicProfileSourceResponseProfileUniversityType0 | Unset = UNSET
    university_name: None | str | Unset = UNSET
    user_bloods: int | Unset = UNSET
    user_follows: int | Unset = UNSET
    user_owns: int | Unset = UNSET
    user_respects: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.public_profile_source_response_profile_university_type_0 import (
            PublicProfileSourceResponseProfileUniversityType0,
        )

        account_id = self.account_id

        avatar = self.avatar

        challenge_bloods = self.challenge_bloods

        country_code = self.country_code

        country_name = self.country_name

        current_rank_progress = self.current_rank_progress

        followed_by_count = self.followed_by_count

        github = self.github

        id = self.id

        joined_date = self.joined_date

        linkedin: None | str | Unset
        if isinstance(self.linkedin, Unset):
            linkedin = UNSET
        else:
            linkedin = self.linkedin

        name = self.name

        next_rank = self.next_rank

        next_rank_points = self.next_rank_points

        points = self.points

        rank = self.rank

        rank_id = self.rank_id

        rank_ownership = self.rank_ownership

        rank_requirement = self.rank_requirement

        ranking = self.ranking

        respects = self.respects

        sso_id = self.sso_id

        system_bloods = self.system_bloods

        system_owns = self.system_owns

        team: dict[str, Any] | Unset = UNSET
        if not isinstance(self.team, Unset):
            team = self.team.to_dict()

        timezone = self.timezone

        twitter: None | str | Unset
        if isinstance(self.twitter, Unset):
            twitter = UNSET
        else:
            twitter = self.twitter

        university: dict[str, Any] | None | Unset
        if isinstance(self.university, Unset):
            university = UNSET
        elif isinstance(
            self.university, PublicProfileSourceResponseProfileUniversityType0
        ):
            university = self.university.to_dict()
        else:
            university = self.university

        university_name: None | str | Unset
        if isinstance(self.university_name, Unset):
            university_name = UNSET
        else:
            university_name = self.university_name

        user_bloods = self.user_bloods

        user_follows = self.user_follows

        user_owns = self.user_owns

        user_respects = self.user_respects

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account_id is not UNSET:
            field_dict["account_id"] = account_id
        if avatar is not UNSET:
            field_dict["avatar"] = avatar
        if challenge_bloods is not UNSET:
            field_dict["challenge_bloods"] = challenge_bloods
        if country_code is not UNSET:
            field_dict["country_code"] = country_code
        if country_name is not UNSET:
            field_dict["country_name"] = country_name
        if current_rank_progress is not UNSET:
            field_dict["current_rank_progress"] = current_rank_progress
        if followed_by_count is not UNSET:
            field_dict["followed_by_count"] = followed_by_count
        if github is not UNSET:
            field_dict["github"] = github
        if id is not UNSET:
            field_dict["id"] = id
        if joined_date is not UNSET:
            field_dict["joined_date"] = joined_date
        if linkedin is not UNSET:
            field_dict["linkedin"] = linkedin
        if name is not UNSET:
            field_dict["name"] = name
        if next_rank is not UNSET:
            field_dict["next_rank"] = next_rank
        if next_rank_points is not UNSET:
            field_dict["next_rank_points"] = next_rank_points
        if points is not UNSET:
            field_dict["points"] = points
        if rank is not UNSET:
            field_dict["rank"] = rank
        if rank_id is not UNSET:
            field_dict["rank_id"] = rank_id
        if rank_ownership is not UNSET:
            field_dict["rank_ownership"] = rank_ownership
        if rank_requirement is not UNSET:
            field_dict["rank_requirement"] = rank_requirement
        if ranking is not UNSET:
            field_dict["ranking"] = ranking
        if respects is not UNSET:
            field_dict["respects"] = respects
        if sso_id is not UNSET:
            field_dict["sso_id"] = sso_id
        if system_bloods is not UNSET:
            field_dict["system_bloods"] = system_bloods
        if system_owns is not UNSET:
            field_dict["system_owns"] = system_owns
        if team is not UNSET:
            field_dict["team"] = team
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
        if twitter is not UNSET:
            field_dict["twitter"] = twitter
        if university is not UNSET:
            field_dict["university"] = university
        if university_name is not UNSET:
            field_dict["university_name"] = university_name
        if user_bloods is not UNSET:
            field_dict["user_bloods"] = user_bloods
        if user_follows is not UNSET:
            field_dict["user_follows"] = user_follows
        if user_owns is not UNSET:
            field_dict["user_owns"] = user_owns
        if user_respects is not UNSET:
            field_dict["user_respects"] = user_respects

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.public_profile_source_response_profile_team import (
            PublicProfileSourceResponseProfileTeam,
        )
        from ..models.public_profile_source_response_profile_university_type_0 import (
            PublicProfileSourceResponseProfileUniversityType0,
        )

        d = dict(src_dict)
        account_id = d.pop("account_id", UNSET)

        avatar = d.pop("avatar", UNSET)

        challenge_bloods = d.pop("challenge_bloods", UNSET)

        country_code = d.pop("country_code", UNSET)

        country_name = d.pop("country_name", UNSET)

        current_rank_progress = d.pop("current_rank_progress", UNSET)

        followed_by_count = d.pop("followed_by_count", UNSET)

        github = d.pop("github", UNSET)

        id = d.pop("id", UNSET)

        joined_date = d.pop("joined_date", UNSET)

        def _parse_linkedin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        linkedin = _parse_linkedin(d.pop("linkedin", UNSET))

        name = d.pop("name", UNSET)

        next_rank = d.pop("next_rank", UNSET)

        next_rank_points = d.pop("next_rank_points", UNSET)

        points = d.pop("points", UNSET)

        rank = d.pop("rank", UNSET)

        rank_id = d.pop("rank_id", UNSET)

        rank_ownership = d.pop("rank_ownership", UNSET)

        rank_requirement = d.pop("rank_requirement", UNSET)

        ranking = d.pop("ranking", UNSET)

        respects = d.pop("respects", UNSET)

        sso_id = d.pop("sso_id", UNSET)

        system_bloods = d.pop("system_bloods", UNSET)

        system_owns = d.pop("system_owns", UNSET)

        _team = d.pop("team", UNSET)
        team: PublicProfileSourceResponseProfileTeam | Unset
        if isinstance(_team, Unset):
            team = UNSET
        else:
            team = PublicProfileSourceResponseProfileTeam.from_dict(_team)

        timezone = d.pop("timezone", UNSET)

        def _parse_twitter(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        twitter = _parse_twitter(d.pop("twitter", UNSET))

        def _parse_university(
            data: object,
        ) -> None | PublicProfileSourceResponseProfileUniversityType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                university_type_0 = (
                    PublicProfileSourceResponseProfileUniversityType0.from_dict(data)
                )

                return university_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | PublicProfileSourceResponseProfileUniversityType0 | Unset, data
            )

        university = _parse_university(d.pop("university", UNSET))

        def _parse_university_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        university_name = _parse_university_name(d.pop("university_name", UNSET))

        user_bloods = d.pop("user_bloods", UNSET)

        user_follows = d.pop("user_follows", UNSET)

        user_owns = d.pop("user_owns", UNSET)

        user_respects = d.pop("user_respects", UNSET)

        public_profile_source_response_profile = cls(
            account_id=account_id,
            avatar=avatar,
            challenge_bloods=challenge_bloods,
            country_code=country_code,
            country_name=country_name,
            current_rank_progress=current_rank_progress,
            followed_by_count=followed_by_count,
            github=github,
            id=id,
            joined_date=joined_date,
            linkedin=linkedin,
            name=name,
            next_rank=next_rank,
            next_rank_points=next_rank_points,
            points=points,
            rank=rank,
            rank_id=rank_id,
            rank_ownership=rank_ownership,
            rank_requirement=rank_requirement,
            ranking=ranking,
            respects=respects,
            sso_id=sso_id,
            system_bloods=system_bloods,
            system_owns=system_owns,
            team=team,
            timezone=timezone,
            twitter=twitter,
            university=university,
            university_name=university_name,
            user_bloods=user_bloods,
            user_follows=user_follows,
            user_owns=user_owns,
            user_respects=user_respects,
        )

        public_profile_source_response_profile.additional_properties = d
        return public_profile_source_response_profile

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
