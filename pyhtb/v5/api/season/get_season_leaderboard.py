from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_season_leaderboard_entity import GetSeasonLeaderboardEntity
from ...models.get_season_leaderboard_season_flavor import (
    GetSeasonLeaderboardSeasonFlavor,
)
from ...models.season_leaderboard_response import SeasonLeaderboardResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    season_id: int,
    *,
    entity: GetSeasonLeaderboardEntity | Unset = UNSET,
    season_flavor: GetSeasonLeaderboardSeasonFlavor | Unset = UNSET,
    country: str | Unset = UNSET,
    keyword: str | Unset = UNSET,
    league_rank: str | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_entity: str | Unset = UNSET
    if not isinstance(entity, Unset):
        json_entity = entity.value

    params["entity"] = json_entity

    json_season_flavor: str | Unset = UNSET
    if not isinstance(season_flavor, Unset):
        json_season_flavor = season_flavor.value

    params["seasonFlavor"] = json_season_flavor

    params["country"] = country

    params["keyword"] = keyword

    params["league_rank"] = league_rank

    params["page"] = page

    params["per_page"] = per_page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/season/{season_id}/leaderboard".format(
            season_id=quote(str(season_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> SeasonLeaderboardResponse | None:
    if response.status_code == 200:
        response_200 = SeasonLeaderboardResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[SeasonLeaderboardResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    season_id: int,
    *,
    client: AuthenticatedClient | Client,
    entity: GetSeasonLeaderboardEntity | Unset = UNSET,
    season_flavor: GetSeasonLeaderboardSeasonFlavor | Unset = UNSET,
    country: str | Unset = UNSET,
    keyword: str | Unset = UNSET,
    league_rank: str | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
) -> Response[SeasonLeaderboardResponse]:
    """Get season leaderboard

     Returns a paginated season leaderboard for the selected entity type and league.

    Args:
        season_id (int):
        entity (GetSeasonLeaderboardEntity | Unset):
        season_flavor (GetSeasonLeaderboardSeasonFlavor | Unset):
        country (str | Unset):
        keyword (str | Unset):
        league_rank (str | Unset):
        page (int | Unset):
        per_page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SeasonLeaderboardResponse]
    """

    kwargs = _get_kwargs(
        season_id=season_id,
        entity=entity,
        season_flavor=season_flavor,
        country=country,
        keyword=keyword,
        league_rank=league_rank,
        page=page,
        per_page=per_page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    season_id: int,
    *,
    client: AuthenticatedClient | Client,
    entity: GetSeasonLeaderboardEntity | Unset = UNSET,
    season_flavor: GetSeasonLeaderboardSeasonFlavor | Unset = UNSET,
    country: str | Unset = UNSET,
    keyword: str | Unset = UNSET,
    league_rank: str | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
) -> SeasonLeaderboardResponse | None:
    """Get season leaderboard

     Returns a paginated season leaderboard for the selected entity type and league.

    Args:
        season_id (int):
        entity (GetSeasonLeaderboardEntity | Unset):
        season_flavor (GetSeasonLeaderboardSeasonFlavor | Unset):
        country (str | Unset):
        keyword (str | Unset):
        league_rank (str | Unset):
        page (int | Unset):
        per_page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SeasonLeaderboardResponse
    """

    return sync_detailed(
        season_id=season_id,
        client=client,
        entity=entity,
        season_flavor=season_flavor,
        country=country,
        keyword=keyword,
        league_rank=league_rank,
        page=page,
        per_page=per_page,
    ).parsed


async def asyncio_detailed(
    season_id: int,
    *,
    client: AuthenticatedClient | Client,
    entity: GetSeasonLeaderboardEntity | Unset = UNSET,
    season_flavor: GetSeasonLeaderboardSeasonFlavor | Unset = UNSET,
    country: str | Unset = UNSET,
    keyword: str | Unset = UNSET,
    league_rank: str | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
) -> Response[SeasonLeaderboardResponse]:
    """Get season leaderboard

     Returns a paginated season leaderboard for the selected entity type and league.

    Args:
        season_id (int):
        entity (GetSeasonLeaderboardEntity | Unset):
        season_flavor (GetSeasonLeaderboardSeasonFlavor | Unset):
        country (str | Unset):
        keyword (str | Unset):
        league_rank (str | Unset):
        page (int | Unset):
        per_page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SeasonLeaderboardResponse]
    """

    kwargs = _get_kwargs(
        season_id=season_id,
        entity=entity,
        season_flavor=season_flavor,
        country=country,
        keyword=keyword,
        league_rank=league_rank,
        page=page,
        per_page=per_page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    season_id: int,
    *,
    client: AuthenticatedClient | Client,
    entity: GetSeasonLeaderboardEntity | Unset = UNSET,
    season_flavor: GetSeasonLeaderboardSeasonFlavor | Unset = UNSET,
    country: str | Unset = UNSET,
    keyword: str | Unset = UNSET,
    league_rank: str | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
) -> SeasonLeaderboardResponse | None:
    """Get season leaderboard

     Returns a paginated season leaderboard for the selected entity type and league.

    Args:
        season_id (int):
        entity (GetSeasonLeaderboardEntity | Unset):
        season_flavor (GetSeasonLeaderboardSeasonFlavor | Unset):
        country (str | Unset):
        keyword (str | Unset):
        league_rank (str | Unset):
        page (int | Unset):
        per_page (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SeasonLeaderboardResponse
    """

    return (
        await asyncio_detailed(
            season_id=season_id,
            client=client,
            entity=entity,
            season_flavor=season_flavor,
            country=country,
            keyword=keyword,
            league_rank=league_rank,
            page=page,
            per_page=per_page,
        )
    ).parsed
