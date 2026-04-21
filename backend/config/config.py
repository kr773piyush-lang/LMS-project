import os
from datetime import timedelta


def _normalized_database_url(default_url):
    raw_url = os.getenv("DATABASE_URL", "").strip()
    if not raw_url:
        return default_url

    if "=" in raw_url and "://" in raw_url:
        raw_url = raw_url.split("=", 1)[1].strip()

    if raw_url.startswith(("'", '"')) and raw_url.endswith(("'", '"')):
        raw_url = raw_url[1:-1]

    return raw_url or default_url


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JSON_SORT_KEYS = False

    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "jwt-secret-key")
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=int(os.getenv("JWT_EXPIRATION_HOURS", 24)))


class DevelopmentConfig(Config):
    DEBUG = True
    TESTING = False
    SQLALCHEMY_ECHO = False
    SQLALCHEMY_DATABASE_URI = _normalized_database_url("sqlite:///school_management_portal.db")


class ProductionConfig(Config):
    DEBUG = False
    TESTING = False
    SQLALCHEMY_DATABASE_URI = _normalized_database_url("sqlite:///school_management_portal.db")


class TestingConfig(Config):
    DEBUG = True
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"


config_dict = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "testing": TestingConfig,
    "default": DevelopmentConfig,
}
