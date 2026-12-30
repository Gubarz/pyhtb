from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_rankings_users_vip import GetRankingsUsersVip
from ...models.message import Message
from ...models.rankings_users_response import RankingsUsersResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    vip: GetRankingsUsersVip | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_vip: int | Unset = UNSET
    if not isinstance(vip, Unset):
        json_vip = vip.value

    params["vip"] = json_vip

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/rankings/users",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Message | RankingsUsersResponse | None:
    if response.status_code == 200:
        response_200 = RankingsUsersResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Message.from_dict(response.json())

        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Message | RankingsUsersResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    vip: GetRankingsUsersVip | Unset = UNSET,
) -> Response[Message | RankingsUsersResponse]:
    """Users

     Retrieves information related to /rankings/users

    Args:
        vip (GetRankingsUsersVip | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Message | RankingsUsersResponse]
    """

    kwargs = _get_kwargs(
        vip=vip,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    vip: GetRankingsUsersVip | Unset = UNSET,
) -> Message | RankingsUsersResponse | None:
    """Users

     Retrieves information related to /rankings/users

    Args:
        vip (GetRankingsUsersVip | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Message | RankingsUsersResponse
    """

    return sync_detailed(
        client=client,
        vip=vip,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    vip: GetRankingsUsersVip | Unset = UNSET,
) -> Response[Message | RankingsUsersResponse]:
    """Users

     Retrieves information related to /rankings/users

    Args:
        vip (GetRankingsUsersVip | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Message | RankingsUsersResponse]
    """

    kwargs = _get_kwargs(
        vip=vip,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    vip: GetRankingsUsersVip | Unset = UNSET,
) -> Message | RankingsUsersResponse | None:
    """Users

     Retrieves information related to /rankings/users

    Args:
        vip (GetRankingsUsersVip | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Message | RankingsUsersResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            vip=vip,
        )
    ).parsed
