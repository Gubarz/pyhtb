from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.subscription_thank_you_source_response import (
    SubscriptionThankYouSourceResponse,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    account_code: str | Unset = UNSET,
    plan_code: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["account_code"] = account_code

    params["plan_code"] = plan_code

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/user/subscriptions/thankyou",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> SubscriptionThankYouSourceResponse | None:
    if 200 <= response.status_code <= 299:
        response_2xx = SubscriptionThankYouSourceResponse.from_dict(response.json())

        return response_2xx

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[SubscriptionThankYouSourceResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    account_code: str | Unset = UNSET,
    plan_code: str | Unset = UNSET,
) -> Response[SubscriptionThankYouSourceResponse]:
    """Get subscription confirmation details

     Returns the subscription confirmation details.

    Args:
        account_code (str | Unset):
        plan_code (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SubscriptionThankYouSourceResponse]
    """

    kwargs = _get_kwargs(
        account_code=account_code,
        plan_code=plan_code,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    account_code: str | Unset = UNSET,
    plan_code: str | Unset = UNSET,
) -> SubscriptionThankYouSourceResponse | None:
    """Get subscription confirmation details

     Returns the subscription confirmation details.

    Args:
        account_code (str | Unset):
        plan_code (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SubscriptionThankYouSourceResponse
    """

    return sync_detailed(
        client=client,
        account_code=account_code,
        plan_code=plan_code,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    account_code: str | Unset = UNSET,
    plan_code: str | Unset = UNSET,
) -> Response[SubscriptionThankYouSourceResponse]:
    """Get subscription confirmation details

     Returns the subscription confirmation details.

    Args:
        account_code (str | Unset):
        plan_code (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SubscriptionThankYouSourceResponse]
    """

    kwargs = _get_kwargs(
        account_code=account_code,
        plan_code=plan_code,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    account_code: str | Unset = UNSET,
    plan_code: str | Unset = UNSET,
) -> SubscriptionThankYouSourceResponse | None:
    """Get subscription confirmation details

     Returns the subscription confirmation details.

    Args:
        account_code (str | Unset):
        plan_code (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SubscriptionThankYouSourceResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            account_code=account_code,
            plan_code=plan_code,
        )
    ).parsed
