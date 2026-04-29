from sqlalchemy.ext.asyncio import create_async_engine, AsyncEngine
from core.config import Config
from typing import Optional

class DBConnector:
    def __init__(self, config: Config):
        self.config = config
        self._engine: Optional[AsyncEngine] = None

    @property
    def engine(self) -> AsyncEngine:
        if self._engine is None:
            # SQLAlchemy async dialect mapping
            # postgresql:// -> postgresql+asyncpg://
            # mysql+pymysql:// -> mysql+aiomysql://
            url = self.config.database_url
            if url.startswith("postgresql://"):
                url = url.replace("postgresql://", "postgresql+asyncpg://")
            elif url.startswith("mysql://"):
                url = url.replace("mysql://", "mysql+aiomysql://")
            
            self._engine = create_async_engine(url, echo=False)
        return self._engine

    async def get_connection(self):
        return await self.engine.connect()
