from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.user_own_review_source_response import UserOwnReviewSourceResponse
from ...types import Response


def _get_kwargs(
    product: str,
    product_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/user/review/{product}/{product_id}".format(
            product=quote(str(product), safe=""),
            product_id=quote(str(product_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | UserOwnReviewSourceResponse | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if 200 <= response.status_code <= 299:
        response_2xx = UserOwnReviewSourceResponse.from_dict(response.json())

        return response_2xx

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | UserOwnReviewSourceResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    product: str,
    product_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | UserOwnReviewSourceResponse]:
    """Get the current user review

     Get the current user review.

    Args:
        product (str):
        product_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | UserOwnReviewSourceResponse]
    """

    kwargs = _get_kwargs(
        product=product,
        product_id=product_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    product: str,
    product_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Any | UserOwnReviewSourceResponse | None:
    """Get the current user review

     Get the current user review.

    Args:
        product (str):
        product_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | UserOwnReviewSourceResponse
    """

    return sync_detailed(
        product=product,
        product_id=product_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    product: str,
    product_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | UserOwnReviewSourceResponse]:
    """Get the current user review

     Get the current user review.

    Args:
        product (str):
        product_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | UserOwnReviewSourceResponse]
    """

    kwargs = _get_kwargs(
        product=product,
        product_id=product_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    product: str,
    product_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Any | UserOwnReviewSourceResponse | None:
    """Get the current user review

     Get the current user review.

    Args:
        product (str):
        product_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | UserOwnReviewSourceResponse
    """

    return (
        await asyncio_detailed(
            product=product,
            product_id=product_id,
            client=client,
        )
    ).parsed
