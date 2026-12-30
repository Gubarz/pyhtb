from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.source_auth_refresh_request import SourceAuthRefreshRequest
from ...models.source_auth_token_response import SourceAuthTokenResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: SourceAuthRefreshRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/login/refresh",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | SourceAuthTokenResponse:
    if 200 <= response.status_code <= 299:
        response_2xx = SourceAuthTokenResponse.from_dict(response.json())

        return response_2xx

    response_default = cast(Any, None)
    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | SourceAuthTokenResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: SourceAuthRefreshRequest | Unset = UNSET,
) -> Response[Any | SourceAuthTokenResponse]:
    """Refresh authentication tokens

     Exchanges a refresh token for authentication tokens.

    Args:
        body (SourceAuthRefreshRequest | Unset): Refresh token.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | SourceAuthTokenResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: SourceAuthRefreshRequest | Unset = UNSET,
) -> Any | SourceAuthTokenResponse | None:
    """Refresh authentication tokens

     Exchanges a refresh token for authentication tokens.

    Args:
        body (SourceAuthRefreshRequest | Unset): Refresh token.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | SourceAuthTokenResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: SourceAuthRefreshRequest | Unset = UNSET,
) -> Response[Any | SourceAuthTokenResponse]:
    """Refresh authentication tokens

     Exchanges a refresh token for authentication tokens.

    Args:
        body (SourceAuthRefreshRequest | Unset): Refresh token.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | SourceAuthTokenResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: SourceAuthRefreshRequest | Unset = UNSET,
) -> Any | SourceAuthTokenResponse | None:
    """Refresh authentication tokens

     Exchanges a refresh token for authentication tokens.

    Args:
        body (SourceAuthRefreshRequest | Unset): Refresh token.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | SourceAuthTokenResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
