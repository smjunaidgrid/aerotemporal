from dataclasses import dataclass
from datetime import datetime
from uuid import UUID


@dataclass
class WorkflowState:

    workflow_id: UUID
    status: str
    created_at: datetime