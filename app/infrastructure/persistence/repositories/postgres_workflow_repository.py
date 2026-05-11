from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.entities.workflow_state import WorkflowState
from app.domain.repositories.workflow_repository import WorkflowRepository

from app.infrastructure.persistence.models import WorkflowModel


class PostgresWorkflowRepository(WorkflowRepository):

    def __init__(self, session: AsyncSession):
        self.session = session

    async def save(
        self,
        workflow: WorkflowState
    ) -> None:

        model = WorkflowModel(
            workflow_id=workflow.workflow_id,
            status=workflow.status,
            created_at=workflow.created_at
        )

        self.session.add(model)

        await self.session.commit()

    async def get_by_id(
        self,
        workflow_id: UUID
    ) -> WorkflowState | None:

        query = select(WorkflowModel).where(
            WorkflowModel.workflow_id == workflow_id
        )

        result = await self.session.execute(query)

        workflow_model = result.scalar_one_or_none()

        if not workflow_model:
            return None

        return WorkflowState(
            workflow_id=workflow_model.workflow_id,
            status=workflow_model.status,
            created_at=workflow_model.created_at
        )