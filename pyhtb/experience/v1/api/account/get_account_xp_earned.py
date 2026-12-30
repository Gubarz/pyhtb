from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.account_xp_earned_point import AccountXpEarnedPoint
from ...models.get_account_xp_earned_period import GetAccountXpEarnedPeriod
from ...types import UNSET, Response, Unset


def _get_kwargs(
    account_id: str,
    *,
    period: GetAccountXpEarnedPeriod | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_period: str | Unset = UNSET
    if not isinstance(period, Unset):
        json_period = period.value

    params["period"] = json_period

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/{account_id}/xp-earned".format(
            account_id=quote(str(account_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> list[AccountXpEarnedPoint] | None:
    if 200 <= response.status_code <= 299:
        response_2xx = []
        _response_2xx = response.json()
        for componentsschemas_account_xp_earned_response_item_data in _response_2xx:
            componentsschemas_account_xp_earned_response_item = (
                AccountXpEarnedPoint.from_dict(
                    componentsschemas_account_xp_earned_response_item_data
                )
            )

            response_2xx.append(componentsschemas_account_xp_earned_response_item)

        return response_2xx

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[list[AccountXpEarnedPoint]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_id: str,
    *,
    client: AuthenticatedClient | Client,
    period: GetAccountXpEarnedPeriod | Unset = UNSET,
) -> Response[list[AccountXpEarnedPoint]]:
    """Get account XP history

     Returns XP history for the specified account and time range.

    Args:
        account_id (str):
        period (GetAccountXpEarnedPeriod | Unset):  Example: 1m.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[AccountXpEarnedPoint]]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        period=period,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_id: str,
    *,
    client: AuthenticatedClient | Client,
    period: GetAccountXpEarnedPeriod | Unset = UNSET,
) -> list[AccountXpEarnedPoint] | None:
    """Get account XP history

     Returns XP history for the specified account and time range.

    Args:
        account_id (str):
        period (GetAccountXpEarnedPeriod | Unset):  Example: 1m.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[AccountXpEarnedPoint]
    """

    return sync_detailed(
        account_id=account_id,
        client=client,
        period=period,
    ).parsed


async def asyncio_detailed(
    account_id: str,
    *,
    client: AuthenticatedClient | Client,
    period: GetAccountXpEarnedPeriod | Unset = UNSET,
) -> Response[list[AccountXpEarnedPoint]]:
    """Get account XP history

     Returns XP history for the specified account and time range.

    Args:
        account_id (str):
        period (GetAccountXpEarnedPeriod | Unset):  Example: 1m.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[AccountXpEarnedPoint]]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        period=period,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_id: str,
    *,
    client: AuthenticatedClient | Client,
    period: GetAccountXpEarnedPeriod | Unset = UNSET,
) -> list[AccountXpEarnedPoint] | None:
    """Get account XP history

     Returns XP history for the specified account and time range.

    Args:
        account_id (str):
        period (GetAccountXpEarnedPeriod | Unset):  Example: 1m.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[AccountXpEarnedPoint]
    """

    return (
        await asyncio_detailed(
            account_id=account_id,
            client=client,
            period=period,
        )
    ).parsed
