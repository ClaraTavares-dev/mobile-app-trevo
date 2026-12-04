from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Configurações da API, lidas do arquivo .env (ou das variáveis de ambiente)."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # App
    APP_NAME: str = "TREVO API"
    APP_ENV: str = "development"
    DEBUG: bool = True

    # Banco de dados
    DATABASE_URL: str = "sqlite:///./trevo.db"

    # Segurança / JWT
    SECRET_KEY: str = "troque-por-uma-chave-secreta-bem-forte"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    RESET_CODE_EXPIRE_MINUTES: int = 15

    # E-mail (recuperação de senha). Se SMTP_HOST ficar vazio e DEBUG=True,
    # o código de recuperação aparece no terminal em vez de ir por e-mail.
    SMTP_HOST: str = ""
    SMTP_PORT: int = 587
    SMTP_USER: str = ""
    SMTP_PASSWORD: str = ""
    EMAIL_FROM: str = "noreply@trevo.app"


settings = Settings()
