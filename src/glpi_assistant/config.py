from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Connection settings for the GLPI High-Level API, read from environment or .env."""

    model_config = SettingsConfigDict(env_file=".env", env_prefix="GLPI_", extra="ignore")

    url: str
    client_id: str
    client_secret: SecretStr
    username: str
    password: SecretStr
