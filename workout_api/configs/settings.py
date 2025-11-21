from pydantic import Field
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DB_URL: str = Field(default='postgresql+asyncpg://workout:workout@db:5432/workout')

#postgresql+asyncpg://workout:workout@db:5432/workout
#postgresql+asyncpg://workout:workout@localhost/workout

settings = Settings()

