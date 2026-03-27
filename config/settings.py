from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    openai_api_key: str = ""
    llm_provider: str = "local"  # or "openai"
    local_llm_model: str = ""  # if using local
    embedding_model: str = "all-MiniLM-L6-v2"
    chunk_size: int = 1000
    chunk_overlap: int = 200
    top_k: int = 5

    class Config:
        env_file = ".env"

settings = Settings()