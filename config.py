from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    greeting: str = "Welcome to the guestbook"
    db_host: str = "localhost"
    db_port: int = 5432
    db_name: str = "guestbook"
    db_user: str = "guestbook"
    db_password: str


settings = Settings()
