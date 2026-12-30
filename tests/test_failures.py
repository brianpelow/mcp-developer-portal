"""A failed read is an error. It is never answered with sample data."""

from __future__ import annotations

import httpx
import pytest

from mcpportal.clients import SourceError
from mcpportal.clients.backstage import BackstageClient
from mcpportal.core.config import PortalConfig
from mcpportal.tools.catalog import search_catalog


def client(handler) -> BackstageClient:
    return BackstageClient("https://bs.example.com", transport=httpx.MockTransport(handler))


@pytest.mark.parametrize("code", [401, 500])
def test_http_errors_raise(code: int) -> None:
    live = client(lambda request: httpx.Response(code))
    for call in (
        live.search_catalog,
        live.list_templates,
        lambda: live.get_entity("Component", "default", "x"),
        lambda: live.get_techdocs("Component", "default", "x"),
    ):
        with pytest.raises(SourceError):
            call()


def test_missing_entity_and_docs_are_none() -> None:
    live = client(lambda request: httpx.Response(404))
    assert live.get_entity("Component", "default", "x") is None
    assert live.get_techdocs("Component", "default", "x") is None


def test_names_cannot_change_the_path() -> None:
    paths: list[bytes] = []

    def handler(request: httpx.Request) -> httpx.Response:
        paths.append(request.url.raw_path)
        return httpx.Response(404)

    client(handler).get_entity("Component", "default", "../../admin")
    assert paths == [b"/api/catalog/entities/by-name/Component/default/..%2F..%2Fadmin"]


def test_sample_results_say_so_and_honor_the_owner_filter() -> None:
    result = search_catalog(PortalConfig(), owner="nobody")
    assert (result["source"], result["count"]) == ("sample", 0)
