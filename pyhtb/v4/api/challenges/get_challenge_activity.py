from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.challenge_activity_response import ChallengeActivityResponse
from ...models.get_challenge_activity_sort_by_item import GetChallengeActivitySortByItem
from ...models.get_challenge_activity_sort_type import GetChallengeActivitySortType
from ...models.message import Message
from ...types import UNSET, Response, Unset


def _get_kwargs(
    challenge_id: int,
    *,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
    sort_by: list[GetChallengeActivitySortByItem] | Unset = UNSET,
    sort_type: GetChallengeActivitySortType | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["page"] = page

    params["per_page"] = per_page

    json_sort_by: list[str] | Unset = UNSET
    if not isinstance(sort_by, Unset):
        json_sort_by = []
        for sort_by_item_data in sort_by:
            sort_by_item = sort_by_item_data.value
            json_sort_by.append(sort_by_item)

    params["sort_by[]"] = json_sort_by

    json_sort_type: str | Unset = UNSET
    if not isinstance(sort_type, Unset):
        json_sort_type = sort_type.value

    params["sort_type"] = json_sort_type

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/challenge/activity/{challenge_id}".format(
            challenge_id=quote(str(challenge_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ChallengeActivityResponse | Message | None:
    if response.status_code == 200:
        response_200 = ChallengeActivityResponse.from_dict(response.json())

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
) -> Response[ChallengeActivityResponse | Message]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    challenge_id: int,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
    sort_by: list[GetChallengeActivitySortByItem] | Unset = UNSET,
    sort_type: GetChallengeActivitySortType | Unset = UNSET,
) -> Response[ChallengeActivityResponse | Message]:
    """List of owns related to a specific challenge

     List challenge activity. The Labs profile sends the shared pagination and sorting fields, including
    `per_page=15&sort_type=desc&sort_by[]=created_at`. The activity feed may return the same rows across
    pages and sort directions.

    Args:
        challenge_id (int):
        page (int | Unset):
        per_page (int | Unset):
        sort_by (list[GetChallengeActivitySortByItem] | Unset):
        sort_type (GetChallengeActivitySortType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChallengeActivityResponse | Message]
    """

    kwargs = _get_kwargs(
        challenge_id=challenge_id,
        page=page,
        per_page=per_page,
        sort_by=sort_by,
        sort_type=sort_type,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    challenge_id: int,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
    sort_by: list[GetChallengeActivitySortByItem] | Unset = UNSET,
    sort_type: GetChallengeActivitySortType | Unset = UNSET,
) -> ChallengeActivityResponse | Message | None:
    """List of owns related to a specific challenge

     List challenge activity. The Labs profile sends the shared pagination and sorting fields, including
    `per_page=15&sort_type=desc&sort_by[]=created_at`. The activity feed may return the same rows across
    pages and sort directions.

    Args:
        challenge_id (int):
        page (int | Unset):
        per_page (int | Unset):
        sort_by (list[GetChallengeActivitySortByItem] | Unset):
        sort_type (GetChallengeActivitySortType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChallengeActivityResponse | Message
    """

    return sync_detailed(
        challenge_id=challenge_id,
        client=client,
        page=page,
        per_page=per_page,
        sort_by=sort_by,
        sort_type=sort_type,
    ).parsed


async def asyncio_detailed(
    challenge_id: int,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
    sort_by: list[GetChallengeActivitySortByItem] | Unset = UNSET,
    sort_type: GetChallengeActivitySortType | Unset = UNSET,
) -> Response[ChallengeActivityResponse | Message]:
    """List of owns related to a specific challenge

     List challenge activity. The Labs profile sends the shared pagination and sorting fields, including
    `per_page=15&sort_type=desc&sort_by[]=created_at`. The activity feed may return the same rows across
    pages and sort directions.

    Args:
        challenge_id (int):
        page (int | Unset):
        per_page (int | Unset):
        sort_by (list[GetChallengeActivitySortByItem] | Unset):
        sort_type (GetChallengeActivitySortType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChallengeActivityResponse | Message]
    """

    kwargs = _get_kwargs(
        challenge_id=challenge_id,
        page=page,
        per_page=per_page,
        sort_by=sort_by,
        sort_type=sort_type,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    challenge_id: int,
    *,
    client: AuthenticatedClient | Client,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
    sort_by: list[GetChallengeActivitySortByItem] | Unset = UNSET,
    sort_type: GetChallengeActivitySortType | Unset = UNSET,
) -> ChallengeActivityResponse | Message | None:
    """List of owns related to a specific challenge

     List challenge activity. The Labs profile sends the shared pagination and sorting fields, including
    `per_page=15&sort_type=desc&sort_by[]=created_at`. The activity feed may return the same rows across
    pages and sort directions.

    Args:
        challenge_id (int):
        page (int | Unset):
        per_page (int | Unset):
        sort_by (list[GetChallengeActivitySortByItem] | Unset):
        sort_type (GetChallengeActivitySortType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChallengeActivityResponse | Message
    """

    return (
        await asyncio_detailed(
            challenge_id=challenge_id,
            client=client,
            page=page,
            per_page=per_page,
            sort_by=sort_by,
            sort_type=sort_type,
        )
    ).parsed
