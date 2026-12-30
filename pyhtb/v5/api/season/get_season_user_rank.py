from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.season_user_rank_response import SeasonUserRankResponse
from ...types import Response


def _get_kwargs(
    season_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/season/{season_id}/user/rank".format(
            season_id=quote(str(season_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> SeasonUserRankResponse | None:
    if response.status_code == 200:
        response_200 = SeasonUserRankResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[SeasonUserRankResponse]:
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
) -> Response[SeasonUserRankResponse]:
    """Get current user season rank

     Returns the signed-in user's league rankings and progress for a season.

    Args:
        season_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SeasonUserRankResponse]
    """

    kwargs = _get_kwargs(
        season_id=season_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    season_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> SeasonUserRankResponse | None:
    """Get current user season rank

     Returns the signed-in user's league rankings and progress for a season.

    Args:
        season_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SeasonUserRankResponse
    """

    return sync_detailed(
        season_id=season_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    season_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[SeasonUserRankResponse]:
    """Get current user season rank

     Returns the signed-in user's league rankings and progress for a season.

    Args:
        season_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SeasonUserRankResponse]
    """

    kwargs = _get_kwargs(
        season_id=season_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    season_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> SeasonUserRankResponse | None:
    """Get current user season rank

     Returns the signed-in user's league rankings and progress for a season.

    Args:
        season_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SeasonUserRankResponse
    """

    return (
        await asyncio_detailed(
            season_id=season_id,
            client=client,
        )
    ).parsed
