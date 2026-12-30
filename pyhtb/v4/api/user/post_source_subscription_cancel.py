from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.source_subscription_cancel_request import SourceSubscriptionCancelRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    subscription_type: str,
    *,
    body: SourceSubscriptionCancelRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/user/subscriptions/{subscription_type}/cancel".format(
            subscription_type=quote(str(subscription_type), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any:
    if 200 <= response.status_code <= 299:
        return None

    return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    subscription_type: str,
    *,
    client: AuthenticatedClient | Client,
    body: SourceSubscriptionCancelRequest | Unset = UNSET,
) -> Response[Any]:
    """Cancel a subscription

     Cancel a subscription.

    Args:
        subscription_type (str):
        body (SourceSubscriptionCancelRequest | Unset): Cancellation reason, secondary reasons,
            and feedback.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        subscription_type=subscription_type,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    subscription_type: str,
    *,
    client: AuthenticatedClient | Client,
    body: SourceSubscriptionCancelRequest | Unset = UNSET,
) -> Response[Any]:
    """Cancel a subscription

     Cancel a subscription.

    Args:
        subscription_type (str):
        body (SourceSubscriptionCancelRequest | Unset): Cancellation reason, secondary reasons,
            and feedback.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        subscription_type=subscription_type,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
