from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.message import Message
from ...models.source_subscription_upgrade_request import (
    SourceSubscriptionUpgradeRequest,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    current_plan: str,
    target_plan: str,
    *,
    body: SourceSubscriptionUpgradeRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/user/subscriptions/upgrade/{current_plan}/to/{target_plan}".format(
            current_plan=quote(str(current_plan), safe=""),
            target_plan=quote(str(target_plan), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | Message:
    if 200 <= response.status_code <= 299:
        response_2xx = cast(Any, None)
        return response_2xx

    response_default = Message.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | Message]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    current_plan: str,
    target_plan: str,
    *,
    client: AuthenticatedClient | Client,
    body: SourceSubscriptionUpgradeRequest | Unset = UNSET,
) -> Response[Any | Message]:
    """Upgrade from the current subscription plan to a target plan

     Upgrade from the current subscription plan to a target plan.

    Args:
        current_plan (str):
        target_plan (str):
        body (SourceSubscriptionUpgradeRequest | Unset): Subscription upgrade.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Message]
    """

    kwargs = _get_kwargs(
        current_plan=current_plan,
        target_plan=target_plan,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    current_plan: str,
    target_plan: str,
    *,
    client: AuthenticatedClient | Client,
    body: SourceSubscriptionUpgradeRequest | Unset = UNSET,
) -> Any | Message | None:
    """Upgrade from the current subscription plan to a target plan

     Upgrade from the current subscription plan to a target plan.

    Args:
        current_plan (str):
        target_plan (str):
        body (SourceSubscriptionUpgradeRequest | Unset): Subscription upgrade.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Message
    """

    return sync_detailed(
        current_plan=current_plan,
        target_plan=target_plan,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    current_plan: str,
    target_plan: str,
    *,
    client: AuthenticatedClient | Client,
    body: SourceSubscriptionUpgradeRequest | Unset = UNSET,
) -> Response[Any | Message]:
    """Upgrade from the current subscription plan to a target plan

     Upgrade from the current subscription plan to a target plan.

    Args:
        current_plan (str):
        target_plan (str):
        body (SourceSubscriptionUpgradeRequest | Unset): Subscription upgrade.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Message]
    """

    kwargs = _get_kwargs(
        current_plan=current_plan,
        target_plan=target_plan,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    current_plan: str,
    target_plan: str,
    *,
    client: AuthenticatedClient | Client,
    body: SourceSubscriptionUpgradeRequest | Unset = UNSET,
) -> Any | Message | None:
    """Upgrade from the current subscription plan to a target plan

     Upgrade from the current subscription plan to a target plan.

    Args:
        current_plan (str):
        target_plan (str):
        body (SourceSubscriptionUpgradeRequest | Unset): Subscription upgrade.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Message
    """

    return (
        await asyncio_detailed(
            current_plan=current_plan,
            target_plan=target_plan,
            client=client,
            body=body,
        )
    ).parsed
