from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


@lru_cache
class Settings(BaseSettings):
	model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="allow")

	# 1. Identidade e Ambiente da API
	app_name: str = "Music Recomendator API"
	environment: str = "development"  # development | production
	api_v1_prefix: str = "/api/v1"
	cors_origins: list[str] = ["http://localhost:5173"]  # URL do submódulo React (app/)

	# 2. Infraestrutura: Neo4j
	neo4j_uri: str = "bolt://localhost:7687"
	neo4j_user: str = "neo4j"
	neo4j_password: str = Field(...)  # Sem valor padrão! Obriga estar no .env para não subir sem senha

	# 3. Infraestrutura: Redis (Cache)
	redis_url: str = "redis://localhost:6379/0"
	cache_ttl_seconds: int = 900

	# 4. Camadas de IA (Estágio 1 e Estágio 2)
	vector_index_name: str = "song_embedding_idx"
	stage1_candidates_k: int = 200
	stage2_top_n: int = 15
	ranker_model_path: str = "artifacts/ranker_lgbm.pkl"


settings = Settings()
