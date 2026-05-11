from datetime import datetime
from uuid import uuid4

from app.domain.entities.workflow_state import WorkflowState
from app.domain.repositories.workflow_repository import WorkflowRepository

from app.application.dto.workflow_dto import WorkflowDTO


class StartWorkflowUseCase:

    def __init__(
        self,
        workflow_repository: WorkflowRepository
    ):
        self.workflow_repository = workflow_repository

    async def execute(
        self,
        status: str
    ) -> WorkflowDTO:

        workflow = WorkflowState(
            workflow_id=uuid4(),
            status=status,
            created_at=datetime.utcnow()
        )

        await self.workflow_repository.save(workflow)

        return WorkflowDTO(
            workflow_id=workflow.workflow_id,
            status=workflow.status,
            created_at=workflow.created_at
        )