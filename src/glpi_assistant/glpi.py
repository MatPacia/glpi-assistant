from typing import Any, Self

import httpx

from glpi_assistant.config import Settings

API_PATH = "/api.php/v2"
TOKEN_PATH = "/api.php/token"


class GlpiError(Exception):
    """Raised when GLPI rejects authentication or a request."""


class GlpiClient:
    """Client for the GLPI High-Level API (v2) authenticated with OAuth2 password grant."""

    def __init__(self, settings: Settings, http: httpx.Client | None = None) -> None:
        self._settings = settings
        self._http = http or httpx.Client(base_url=settings.url.rstrip("/"), timeout=30)

    def __enter__(self) -> Self:
        self._authenticate()
        return self

    def __exit__(self, *_: object) -> None:
        self._http.close()

    def get(self, path: str, params: dict[str, Any] | None = None) -> Any:
        response = self._http.get(f"{API_PATH}{path}", params=params)
        if response.is_error:
            raise GlpiError(f"GET {path} failed: {response.status_code} {response.text}")
        return response.json()

    def _authenticate(self) -> None:
        response = self._http.post(
            TOKEN_PATH,
            data={
                "grant_type": "password",
                "client_id": self._settings.client_id,
                "client_secret": self._settings.client_secret.get_secret_value(),
                "username": self._settings.username,
                "password": self._settings.password.get_secret_value(),
                "scope": "api",
            },
        )
        if response.is_error:
            raise GlpiError(f"Authentication failed: {response.status_code} {response.text}")
        self._http.headers["Authorization"] = f"Bearer {response.json()['access_token']}"
