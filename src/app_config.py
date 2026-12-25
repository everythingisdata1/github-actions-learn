from pydantic_settings import BaseSettings, SettingsConfigDict


class AppConfig(BaseSettings):
    app_name: str
    port: int = 8080
    api_prefix: str = "/githubAction"
    debug: bool = True

    model_config = SettingsConfigDict(
        env_file='.env',
        env_file_encoding='utf-8'
    )


def get_app_config():
    return AppConfig()
