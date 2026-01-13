from decouple import config

DATABASE_URL = config("DATABASE_URL")
DATABASE_URL_TEST = config("DATABASE_URL_TEST", default="sqlite:///:memory:")
API_VERSION = config("API_VERSION", default="v1")
CORS_ORIGINS = config("CORS_ORIGINS", default="http://localhost:3000")
LOG_LEVEL = config("LOG_LEVEL", default="INFO")
APP_NAME = config("APP_NAME", default="Todo App")
APP_VERSION = config("APP_VERSION", default="1.0.0")
