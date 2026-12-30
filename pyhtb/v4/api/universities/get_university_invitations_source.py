from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.university_invitations_source_response import (
    UniversityInvitationsSourceResponse,
)
from ...types import Response


def _get_kwargs(
    university_id: Any,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/university/invitations/{university_id}".format(
            university_id=quote(str(university_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> UniversityInvitationsSourceResponse | None:
    if 200 <= response.status_code <= 299:
        response_2xx = UniversityInvitationsSourceResponse.from_dict(response.json())

        return response_2xx

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[UniversityInvitationsSourceResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    university_id: Any,
    *,
    client: AuthenticatedClient | Client,
) -> Response[UniversityInvitationsSourceResponse]:
    """List university invitation requests

     List university invitation requests.

    Args:
        university_id (Any):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UniversityInvitationsSourceResponse]
    """

    kwargs = _get_kwargs(
        university_id=university_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    university_id: Any,
    *,
    client: AuthenticatedClient | Client,
) -> UniversityInvitationsSourceResponse | None:
    """List university invitation requests

     List university invitation requests.

    Args:
        university_id (Any):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UniversityInvitationsSourceResponse
    """

    return sync_detailed(
        university_id=university_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    university_id: Any,
    *,
    client: AuthenticatedClient | Client,
) -> Response[UniversityInvitationsSourceResponse]:
    """List university invitation requests

     List university invitation requests.

    Args:
        university_id (Any):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UniversityInvitationsSourceResponse]
    """

    kwargs = _get_kwargs(
        university_id=university_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    university_id: Any,
    *,
    client: AuthenticatedClient | Client,
) -> UniversityInvitationsSourceResponse | None:
    """List university invitation requests

     List university invitation requests.

    Args:
        university_id (Any):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UniversityInvitationsSourceResponse
    """

    return (
        await asyncio_detailed(
            university_id=university_id,
            client=client,
        )
    ).parsed
