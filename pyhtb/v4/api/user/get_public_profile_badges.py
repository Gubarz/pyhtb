from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.message import Message
from ...models.public_profile_badges_source_response import (
    PublicProfileBadgesSourceResponse,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    user_id: int,
    *,
    rare: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["rare"] = rare

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/profile/badges/{user_id}".format(
            user_id=quote(str(user_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Message | PublicProfileBadgesSourceResponse | None:
    if response.status_code == 200:
        response_200 = PublicProfileBadgesSourceResponse.from_dict(response.json())

        return response_200

    if response.status_code == 404:
        response_404 = Message.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Message | PublicProfileBadgesSourceResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    user_id: int,
    *,
    client: AuthenticatedClient | Client,
    rare: int | Unset = UNSET,
) -> Response[Message | PublicProfileBadgesSourceResponse]:
    """List public-profile badges

     List public-profile badges.

    Args:
        user_id (int):
        rare (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Message | PublicProfileBadgesSourceResponse]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        rare=rare,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    user_id: int,
    *,
    client: AuthenticatedClient | Client,
    rare: int | Unset = UNSET,
) -> Message | PublicProfileBadgesSourceResponse | None:
    """List public-profile badges

     List public-profile badges.

    Args:
        user_id (int):
        rare (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Message | PublicProfileBadgesSourceResponse
    """

    return sync_detailed(
        user_id=user_id,
        client=client,
        rare=rare,
    ).parsed


async def asyncio_detailed(
    user_id: int,
    *,
    client: AuthenticatedClient | Client,
    rare: int | Unset = UNSET,
) -> Response[Message | PublicProfileBadgesSourceResponse]:
    """List public-profile badges

     List public-profile badges.

    Args:
        user_id (int):
        rare (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Message | PublicProfileBadgesSourceResponse]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        rare=rare,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    user_id: int,
    *,
    client: AuthenticatedClient | Client,
    rare: int | Unset = UNSET,
) -> Message | PublicProfileBadgesSourceResponse | None:
    """List public-profile badges

     List public-profile badges.

    Args:
        user_id (int):
        rare (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Message | PublicProfileBadgesSourceResponse
    """

    return (
        await asyncio_detailed(
            user_id=user_id,
            client=client,
            rare=rare,
        )
    ).parsed
