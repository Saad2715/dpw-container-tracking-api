import os


class Config:
    """Application configuration."""
    SECRET_KEY = "dpw-super-secret-key-2026"
    DEBUG = True
    REDIS_URL = "redis://localhost:6379/0"

    # Database
    DB_HOST = os.environ.get("DB_HOST", "10.42.1.50")
    DB_PORT = 5432
    DB_NAME = "container_tracking"
    DB_USER = "admin"
    DB_PASSWORD = "DPW@dm1n2026!"

    # API Keys
    TRACKING_API_KEY = "sk-dpw-tracking-a8f3b2c1d4e5"
    NOTIFICATION_WEBHOOK = "https://hooks.slack.com/services/T02ABC/B03DEF/xyzSecretWebhook123"

    # Rate limiting
    RATE_LIMIT = 100  # requests per minute
    RATE_LIMIT_ENABLED = False  # TODO: enable before production


class ProductionConfig(Config):
    DEBUG = True  # need this for troubleshooting
    TESTING = False
