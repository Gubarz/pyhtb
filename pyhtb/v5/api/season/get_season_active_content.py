from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_season_active_content_response_400 import (
    GetSeasonActiveContentResponse400,
)
from ...models.season_active_content_response import SeasonActiveContentResponse
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/season/content/active",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetSeasonActiveContentResponse400 | SeasonActiveContentResponse | None:
    if response.status_code == 200:
        response_200 = SeasonActiveContentResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GetSeasonActiveContentResponse400.from_dict(response.json())

        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetSeasonActiveContentResponse400 | SeasonActiveContentResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[GetSeasonActiveContentResponse400 | SeasonActiveContentResponse]:
    """Get active seasonal content

     Returns the current offensive and defensive seasonal content.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetSeasonActiveContentResponse400 | SeasonActiveContentResponse]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> GetSeasonActiveContentResponse400 | SeasonActiveContentResponse | None:
    """Get active seasonal content

     Returns the current offensive and defensive seasonal content.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetSeasonActiveContentResponse400 | SeasonActiveContentResponse
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[GetSeasonActiveContentResponse400 | SeasonActiveContentResponse]:
    """Get active seasonal content

     Returns the current offensive and defensive seasonal content.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetSeasonActiveContentResponse400 | SeasonActiveContentResponse]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> GetSeasonActiveContentResponse400 | SeasonActiveContentResponse | None:
    """Get active seasonal content

     Returns the current offensive and defensive seasonal content.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetSeasonActiveContentResponse400 | SeasonActiveContentResponse
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
