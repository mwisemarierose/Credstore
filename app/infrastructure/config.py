from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    MYSQL_URL: str = "mysql+aiomysql://root:password@localhost/products"
    MONGODB_URL: str = "mongodb://localhost:27017"
    MONGODB_DB_NAME: str = "verification"
    USE_MOCK_STORAGE: bool = True # Set to True for zero-dependency run

    class Config:
        env_file = ".env"

settings = Settings()
