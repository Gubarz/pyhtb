from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.message import Message
from ...models.message_success import MessageSuccess
from ...models.spawn_request import SpawnRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: SpawnRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/vm/terminate",
    }

    if isinstance(body, SpawnRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, SpawnRequest):
        _kwargs["data"] = body.to_dict()
        headers["Content-Type"] = "application/x-www-form-urlencoded"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Message | MessageSuccess | None:
    if response.status_code == 200:
        response_200 = MessageSuccess.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Message.from_dict(response.json())

        return response_400

    if response.status_code == 500:
        response_500 = Message.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Message | MessageSuccess]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SpawnRequest | Unset = UNSET,
) -> Response[Message | MessageSuccess]:
    """Terminate a machine / SP

     Terminate a virtual machine.

    Args:
        body (SpawnRequest): Schema definition for Spawn Request
        body (SpawnRequest): Schema definition for Spawn Request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Message | MessageSuccess]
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
    client: AuthenticatedClient | Client,
    body: SpawnRequest | Unset = UNSET,
) -> Message | MessageSuccess | None:
    """Terminate a machine / SP

     Terminate a virtual machine.

    Args:
        body (SpawnRequest): Schema definition for Spawn Request
        body (SpawnRequest): Schema definition for Spawn Request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Message | MessageSuccess
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SpawnRequest | Unset = UNSET,
) -> Response[Message | MessageSuccess]:
    """Terminate a machine / SP

     Terminate a virtual machine.

    Args:
        body (SpawnRequest): Schema definition for Spawn Request
        body (SpawnRequest): Schema definition for Spawn Request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Message | MessageSuccess]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SpawnRequest | Unset = UNSET,
) -> Message | MessageSuccess | None:
    """Terminate a machine / SP

     Terminate a virtual machine.

    Args:
        body (SpawnRequest): Schema definition for Spawn Request
        body (SpawnRequest): Schema definition for Spawn Request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Message | MessageSuccess
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
