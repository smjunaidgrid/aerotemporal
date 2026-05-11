import asyncio

from app.infrastructure.persistence.postgres import engine
from app.infrastructure.persistence.base import Base


#####
from app.infrastructure.persistence.models import WorkflowModel


async def init_db():

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    print("Database tables created.")


if __name__ == "__main__":
    asyncio.run(init_db())