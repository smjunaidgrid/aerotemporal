from app.infrastructure.persistence.postgres import AsyncSessionLocal

from app.infrastructure.persistence.repositories.postgres_workflow_repository import (
    PostgresWorkflowRepository
)

from app.application.use_cases.start_workflow import (
    StartWorkflowUseCase
)


class Container:

    async def get_start_workflow_use_case(self):

        session = AsyncSessionLocal()

        repository = PostgresWorkflowRepository(session)

        return StartWorkflowUseCase(repository)