from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.source_auth_sso_redirect_response import SourceAuthSsoRedirectResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    redirect: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["redirect"] = redirect

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/sso/redirect",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | SourceAuthSsoRedirectResponse:
    if 200 <= response.status_code <= 299:
        response_2xx = SourceAuthSsoRedirectResponse.from_dict(response.json())

        return response_2xx

    response_default = cast(Any, None)
    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | SourceAuthSsoRedirectResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    redirect: str | Unset = UNSET,
) -> Response[Any | SourceAuthSsoRedirectResponse]:
    """Get the SSO redirect

     Returns the redirect target for SSO sign-in.

    Args:
        redirect (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | SourceAuthSsoRedirectResponse]
    """

    kwargs = _get_kwargs(
        redirect=redirect,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    redirect: str | Unset = UNSET,
) -> Any | SourceAuthSsoRedirectResponse | None:
    """Get the SSO redirect

     Returns the redirect target for SSO sign-in.

    Args:
        redirect (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | SourceAuthSsoRedirectResponse
    """

    return sync_detailed(
        client=client,
        redirect=redirect,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    redirect: str | Unset = UNSET,
) -> Response[Any | SourceAuthSsoRedirectResponse]:
    """Get the SSO redirect

     Returns the redirect target for SSO sign-in.

    Args:
        redirect (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | SourceAuthSsoRedirectResponse]
    """

    kwargs = _get_kwargs(
        redirect=redirect,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    redirect: str | Unset = UNSET,
) -> Any | SourceAuthSsoRedirectResponse | None:
    """Get the SSO redirect

     Returns the redirect target for SSO sign-in.

    Args:
        redirect (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | SourceAuthSsoRedirectResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            redirect=redirect,
        )
    ).parsed
