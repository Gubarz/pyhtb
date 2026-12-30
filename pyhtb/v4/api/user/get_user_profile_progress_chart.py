from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_user_profile_progress_chart_content_type import (
    GetUserProfileProgressChartContentType,
)
from ...models.get_user_profile_progress_chart_duration import (
    GetUserProfileProgressChartDuration,
)
from ...models.user_profile_progress_chart_response import (
    UserProfileProgressChartResponse,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    user_id: int,
    *,
    content_type: GetUserProfileProgressChartContentType | Unset = UNSET,
    duration: GetUserProfileProgressChartDuration | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_content_type: str | Unset = UNSET
    if not isinstance(content_type, Unset):
        json_content_type = content_type.value

    params["content_type"] = json_content_type

    json_duration: str | Unset = UNSET
    if not isinstance(duration, Unset):
        json_duration = duration.value

    params["duration"] = json_duration

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/users/{user_id}/profile/progress/chart".format(
            user_id=quote(str(user_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> UserProfileProgressChartResponse | None:
    if response.status_code == 200:
        response_200 = UserProfileProgressChartResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[UserProfileProgressChartResponse]:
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
    content_type: GetUserProfileProgressChartContentType | Unset = UNSET,
    duration: GetUserProfileProgressChartDuration | Unset = UNSET,
) -> Response[UserProfileProgressChartResponse]:
    """User Profile Progress Chart

     Returns progress chart points for the selected content type and time range.

    Args:
        user_id (int):
        content_type (GetUserProfileProgressChartContentType | Unset):  Example: machines.
        duration (GetUserProfileProgressChartDuration | Unset):  Example: 1M.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UserProfileProgressChartResponse]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        content_type=content_type,
        duration=duration,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    user_id: int,
    *,
    client: AuthenticatedClient | Client,
    content_type: GetUserProfileProgressChartContentType | Unset = UNSET,
    duration: GetUserProfileProgressChartDuration | Unset = UNSET,
) -> UserProfileProgressChartResponse | None:
    """User Profile Progress Chart

     Returns progress chart points for the selected content type and time range.

    Args:
        user_id (int):
        content_type (GetUserProfileProgressChartContentType | Unset):  Example: machines.
        duration (GetUserProfileProgressChartDuration | Unset):  Example: 1M.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UserProfileProgressChartResponse
    """

    return sync_detailed(
        user_id=user_id,
        client=client,
        content_type=content_type,
        duration=duration,
    ).parsed


async def asyncio_detailed(
    user_id: int,
    *,
    client: AuthenticatedClient | Client,
    content_type: GetUserProfileProgressChartContentType | Unset = UNSET,
    duration: GetUserProfileProgressChartDuration | Unset = UNSET,
) -> Response[UserProfileProgressChartResponse]:
    """User Profile Progress Chart

     Returns progress chart points for the selected content type and time range.

    Args:
        user_id (int):
        content_type (GetUserProfileProgressChartContentType | Unset):  Example: machines.
        duration (GetUserProfileProgressChartDuration | Unset):  Example: 1M.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UserProfileProgressChartResponse]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        content_type=content_type,
        duration=duration,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    user_id: int,
    *,
    client: AuthenticatedClient | Client,
    content_type: GetUserProfileProgressChartContentType | Unset = UNSET,
    duration: GetUserProfileProgressChartDuration | Unset = UNSET,
) -> UserProfileProgressChartResponse | None:
    """User Profile Progress Chart

     Returns progress chart points for the selected content type and time range.

    Args:
        user_id (int):
        content_type (GetUserProfileProgressChartContentType | Unset):  Example: machines.
        duration (GetUserProfileProgressChartDuration | Unset):  Example: 1M.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UserProfileProgressChartResponse
    """

    return (
        await asyncio_detailed(
            user_id=user_id,
            client=client,
            content_type=content_type,
            duration=duration,
        )
    ).parsed
