from pydantic_settings import BaseSettings,SettingsConfigDict


_base_config = SettingsConfigDict(
    env_file="app/.env",
    extra='ignore',
    env_ignore_empty=True
)
class DataBaseSettings(BaseSettings):
    ASYNC_DB_LINK:str

    model_config = _base_config


DATABASE_SETTINGS = DataBaseSettings()

    