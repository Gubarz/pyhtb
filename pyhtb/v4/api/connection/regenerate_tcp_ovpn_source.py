from http import HTTPStatus
from io import BytesIO
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...types import File, Response


def _get_kwargs(
    vpn_id: Any,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/access/ovpnfile/{vpn_id}/1/1".format(
            vpn_id=quote(str(vpn_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> File | None:
    if 200 <= response.status_code <= 299:
        response_2xx = File(payload=BytesIO(response.content))

        return response_2xx

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[File]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    vpn_id: Any,
    *,
    client: AuthenticatedClient | Client,
) -> Response[File]:
    """Regenerate TCP VPN configuration

     Regenerates VPN credentials and downloads the replacement configuration.

    Args:
        vpn_id (Any):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[File]
    """

    kwargs = _get_kwargs(
        vpn_id=vpn_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    vpn_id: Any,
    *,
    client: AuthenticatedClient | Client,
) -> File | None:
    """Regenerate TCP VPN configuration

     Regenerates VPN credentials and downloads the replacement configuration.

    Args:
        vpn_id (Any):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        File
    """

    return sync_detailed(
        vpn_id=vpn_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    vpn_id: Any,
    *,
    client: AuthenticatedClient | Client,
) -> Response[File]:
    """Regenerate TCP VPN configuration

     Regenerates VPN credentials and downloads the replacement configuration.

    Args:
        vpn_id (Any):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[File]
    """

    kwargs = _get_kwargs(
        vpn_id=vpn_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    vpn_id: Any,
    *,
    client: AuthenticatedClient | Client,
) -> File | None:
    """Regenerate TCP VPN configuration

     Regenerates VPN credentials and downloads the replacement configuration.

    Args:
        vpn_id (Any):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        File
    """

    return (
        await asyncio_detailed(
            vpn_id=vpn_id,
            client=client,
        )
    ).parsed
