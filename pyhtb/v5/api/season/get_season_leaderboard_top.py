from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_season_leaderboard_top_entity import GetSeasonLeaderboardTopEntity
from ...models.get_season_leaderboard_top_season_flavor import (
    GetSeasonLeaderboardTopSeasonFlavor,
)
from ...models.season_leaderboard_top_response import SeasonLeaderboardTopResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    season_id: int,
    *,
    entity: GetSeasonLeaderboardTopEntity | Unset = UNSET,
    season_flavor: GetSeasonLeaderboardTopSeasonFlavor | Unset = UNSET,
    number: int | Unset = UNSET,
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

    params["number"] = number

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/season/{season_id}/leaderboard/top".format(
            season_id=quote(str(season_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> SeasonLeaderboardTopResponse | None:
    if response.status_code == 200:
        response_200 = SeasonLeaderboardTopResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[SeasonLeaderboardTopResponse]:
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
    entity: GetSeasonLeaderboardTopEntity | Unset = UNSET,
    season_flavor: GetSeasonLeaderboardTopSeasonFlavor | Unset = UNSET,
    number: int | Unset = UNSET,
) -> Response[SeasonLeaderboardTopResponse]:
    """Get top season leaderboard entries

     Returns the top-ranked players or teams for a season and league.

    Args:
        season_id (int):
        entity (GetSeasonLeaderboardTopEntity | Unset):
        season_flavor (GetSeasonLeaderboardTopSeasonFlavor | Unset):
        number (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SeasonLeaderboardTopResponse]
    """

    kwargs = _get_kwargs(
        season_id=season_id,
        entity=entity,
        season_flavor=season_flavor,
        number=number,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    season_id: int,
    *,
    client: AuthenticatedClient | Client,
    entity: GetSeasonLeaderboardTopEntity | Unset = UNSET,
    season_flavor: GetSeasonLeaderboardTopSeasonFlavor | Unset = UNSET,
    number: int | Unset = UNSET,
) -> SeasonLeaderboardTopResponse | None:
    """Get top season leaderboard entries

     Returns the top-ranked players or teams for a season and league.

    Args:
        season_id (int):
        entity (GetSeasonLeaderboardTopEntity | Unset):
        season_flavor (GetSeasonLeaderboardTopSeasonFlavor | Unset):
        number (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SeasonLeaderboardTopResponse
    """

    return sync_detailed(
        season_id=season_id,
        client=client,
        entity=entity,
        season_flavor=season_flavor,
        number=number,
    ).parsed


async def asyncio_detailed(
    season_id: int,
    *,
    client: AuthenticatedClient | Client,
    entity: GetSeasonLeaderboardTopEntity | Unset = UNSET,
    season_flavor: GetSeasonLeaderboardTopSeasonFlavor | Unset = UNSET,
    number: int | Unset = UNSET,
) -> Response[SeasonLeaderboardTopResponse]:
    """Get top season leaderboard entries

     Returns the top-ranked players or teams for a season and league.

    Args:
        season_id (int):
        entity (GetSeasonLeaderboardTopEntity | Unset):
        season_flavor (GetSeasonLeaderboardTopSeasonFlavor | Unset):
        number (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SeasonLeaderboardTopResponse]
    """

    kwargs = _get_kwargs(
        season_id=season_id,
        entity=entity,
        season_flavor=season_flavor,
        number=number,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    season_id: int,
    *,
    client: AuthenticatedClient | Client,
    entity: GetSeasonLeaderboardTopEntity | Unset = UNSET,
    season_flavor: GetSeasonLeaderboardTopSeasonFlavor | Unset = UNSET,
    number: int | Unset = UNSET,
) -> SeasonLeaderboardTopResponse | None:
    """Get top season leaderboard entries

     Returns the top-ranked players or teams for a season and league.

    Args:
        season_id (int):
        entity (GetSeasonLeaderboardTopEntity | Unset):
        season_flavor (GetSeasonLeaderboardTopSeasonFlavor | Unset):
        number (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SeasonLeaderboardTopResponse
    """

    return (
        await asyncio_detailed(
            season_id=season_id,
            client=client,
            entity=entity,
            season_flavor=season_flavor,
            number=number,
        )
    ).parsed
