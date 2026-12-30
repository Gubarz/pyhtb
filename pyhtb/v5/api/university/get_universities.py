from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.generic_error_response import GenericErrorResponse
from ...models.get_universities_sort_type import GetUniversitiesSortType
from ...models.universities_response import UniversitiesResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    per_page: int | Unset = UNSET,
    page: int | Unset = UNSET,
    name: str | Unset = UNSET,
    country_code: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_type: GetUniversitiesSortType | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["per_page"] = per_page

    params["page"] = page

    params["name"] = name

    params["country_code"] = country_code

    params["sort_by"] = sort_by

    json_sort_type: str | Unset = UNSET
    if not isinstance(sort_type, Unset):
        json_sort_type = sort_type.value

    params["sort_type"] = json_sort_type

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/universities",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GenericErrorResponse | UniversitiesResponse | None:
    if response.status_code == 200:
        response_200 = UniversitiesResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GenericErrorResponse.from_dict(response.json())

        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GenericErrorResponse | UniversitiesResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    per_page: int | Unset = UNSET,
    page: int | Unset = UNSET,
    name: str | Unset = UNSET,
    country_code: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_type: GetUniversitiesSortType | Unset = UNSET,
) -> Response[GenericErrorResponse | UniversitiesResponse]:
    """Get Universities

     Universities

    Args:
        per_page (int | Unset):
        page (int | Unset):
        name (str | Unset):
        country_code (str | Unset):
        sort_by (str | Unset):
        sort_type (GetUniversitiesSortType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GenericErrorResponse | UniversitiesResponse]
    """

    kwargs = _get_kwargs(
        per_page=per_page,
        page=page,
        name=name,
        country_code=country_code,
        sort_by=sort_by,
        sort_type=sort_type,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    per_page: int | Unset = UNSET,
    page: int | Unset = UNSET,
    name: str | Unset = UNSET,
    country_code: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_type: GetUniversitiesSortType | Unset = UNSET,
) -> GenericErrorResponse | UniversitiesResponse | None:
    """Get Universities

     Universities

    Args:
        per_page (int | Unset):
        page (int | Unset):
        name (str | Unset):
        country_code (str | Unset):
        sort_by (str | Unset):
        sort_type (GetUniversitiesSortType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GenericErrorResponse | UniversitiesResponse
    """

    return sync_detailed(
        client=client,
        per_page=per_page,
        page=page,
        name=name,
        country_code=country_code,
        sort_by=sort_by,
        sort_type=sort_type,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    per_page: int | Unset = UNSET,
    page: int | Unset = UNSET,
    name: str | Unset = UNSET,
    country_code: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_type: GetUniversitiesSortType | Unset = UNSET,
) -> Response[GenericErrorResponse | UniversitiesResponse]:
    """Get Universities

     Universities

    Args:
        per_page (int | Unset):
        page (int | Unset):
        name (str | Unset):
        country_code (str | Unset):
        sort_by (str | Unset):
        sort_type (GetUniversitiesSortType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GenericErrorResponse | UniversitiesResponse]
    """

    kwargs = _get_kwargs(
        per_page=per_page,
        page=page,
        name=name,
        country_code=country_code,
        sort_by=sort_by,
        sort_type=sort_type,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    per_page: int | Unset = UNSET,
    page: int | Unset = UNSET,
    name: str | Unset = UNSET,
    country_code: str | Unset = UNSET,
    sort_by: str | Unset = UNSET,
    sort_type: GetUniversitiesSortType | Unset = UNSET,
) -> GenericErrorResponse | UniversitiesResponse | None:
    """Get Universities

     Universities

    Args:
        per_page (int | Unset):
        page (int | Unset):
        name (str | Unset):
        country_code (str | Unset):
        sort_by (str | Unset):
        sort_type (GetUniversitiesSortType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GenericErrorResponse | UniversitiesResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            per_page=per_page,
            page=page,
            name=name,
            country_code=country_code,
            sort_by=sort_by,
            sort_type=sort_type,
        )
    ).parsed
