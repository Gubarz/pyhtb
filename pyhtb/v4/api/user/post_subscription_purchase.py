from http import HTTPStatus
from typing import Any, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...models.subscription_payment_error import SubscriptionPaymentError
from ...models.subscription_purchase_request import SubscriptionPurchaseRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: SubscriptionPurchaseRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/user/subscriptions/purchase",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | SubscriptionPaymentError:
    if response.status_code == 409:
        response_409 = SubscriptionPaymentError.from_dict(response.json())

        return response_409

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if 200 <= response.status_code <= 299:
        response_2xx = cast(Any, None)
        return response_2xx

    response_default = SubscriptionPaymentError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | SubscriptionPaymentError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SubscriptionPurchaseRequest | Unset = UNSET,
) -> Response[Any | SubscriptionPaymentError]:
    """Purchase a subscription

     Submits a subscription purchase for the selected plan and currency.

    Args:
        body (SubscriptionPurchaseRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | SubscriptionPaymentError]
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
    body: SubscriptionPurchaseRequest | Unset = UNSET,
) -> Any | SubscriptionPaymentError | None:
    """Purchase a subscription

     Submits a subscription purchase for the selected plan and currency.

    Args:
        body (SubscriptionPurchaseRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | SubscriptionPaymentError
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SubscriptionPurchaseRequest | Unset = UNSET,
) -> Response[Any | SubscriptionPaymentError]:
    """Purchase a subscription

     Submits a subscription purchase for the selected plan and currency.

    Args:
        body (SubscriptionPurchaseRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | SubscriptionPaymentError]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SubscriptionPurchaseRequest | Unset = UNSET,
) -> Any | SubscriptionPaymentError | None:
    """Purchase a subscription

     Submits a subscription purchase for the selected plan and currency.

    Args:
        body (SubscriptionPurchaseRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | SubscriptionPaymentError
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
