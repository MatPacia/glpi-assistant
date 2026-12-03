import httpx
import pytest
import respx
from pydantic import SecretStr

from glpi_assistant.config import Settings
from glpi_assistant.glpi import GlpiClient, GlpiError

BASE_URL = "http://glpi.test"


@pytest.fixture
def settings() -> Settings:
    return Settings(
        url=BASE_URL,
        client_id="client",
        client_secret=SecretStr("secret"),
        username="user",
        password=SecretStr("pass"),
    )


@respx.mock
def test_get_sends_bearer_token_from_password_grant(settings: Settings) -> None:
    token_route = respx.post(f"{BASE_URL}/api.php/token").respond(
        json={"access_token": "abc", "token_type": "Bearer"}
    )
    me_route = respx.get(f"{BASE_URL}/api.php/v2/Administration/User/Me").respond(
        json={"id": 2, "username": "glpi"}
    )

    with GlpiClient(settings) as glpi:
        user = glpi.get("/Administration/User/Me")

    assert user == {"id": 2, "username": "glpi"}
    assert b"grant_type=password" in token_route.calls.last.request.content
    assert me_route.calls.last.request.headers["Authorization"] == "Bearer abc"


@respx.mock
def test_failed_authentication_raises(settings: Settings) -> None:
    respx.post(f"{BASE_URL}/api.php/token").mock(return_value=httpx.Response(401))

    with pytest.raises(GlpiError, match="Authentication failed"), GlpiClient(settings):
        pass
