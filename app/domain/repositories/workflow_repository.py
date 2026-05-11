from abc import ABC, abstractmethod
from uuid import UUID

from app.domain.entities.workflow_state import WorkflowState


class WorkflowRepository(ABC):

    @abstractmethod
    async def save(
        self,
        workflow: WorkflowState
    ) -> None:
        pass

    @abstractmethod
    async def get_by_id(
        self,
        workflow_id: UUID
    ) -> WorkflowState | None:
        pass