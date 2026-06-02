"""Gemeinsame pytest-Fixtures für die Tests."""

from typing import Any

import httpx
import pytest
from pytest_httpx import HTTPXMock

from redmine_client import AsyncRedmineClient, RedmineClient


@pytest.fixture
def client():
    """Erstellt einen synchronen Test-Client."""
    return RedmineClient("https://redmine.example.com", "test-api-key")


@pytest.fixture
def async_client():
    """Erstellt einen asynchronen Test-Client."""
    return AsyncRedmineClient("https://redmine.example.com", "test-api-key")


@pytest.fixture
def get_request(httpx_mock: HTTPXMock):
    """Liefert den passenden Mock-Request und stellt sicher, dass er existiert.

    Kapselt das wiederkehrende Muster aus ``httpx_mock.get_request()`` plus
    ``assert request is not None``, sodass der Rückgabewert garantiert ein
    ``httpx.Request`` (und nicht ``None``) ist.
    """

    def _get_request(**matchers: Any) -> httpx.Request:
        request = httpx_mock.get_request(**matchers)
        assert request is not None
        return request

    return _get_request
