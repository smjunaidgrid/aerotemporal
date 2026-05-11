from fastapi import APIRouter

from app.bootstrap.container import Container

from app.presentation.schemas.workflow_schema import (
    CreateWorkflowRequest
)

router = APIRouter(
    prefix="/workflows",
    tags=["Workflows"]
)

container = Container()


@router.post("/")
async def create_workflow(
    request: CreateWorkflowRequest
):

    use_case = (
        await container.get_start_workflow_use_case()
    )

    workflow = await use_case.execute(
        status=request.status
    )

    return {
        "workflow_id": str(workflow.workflow_id),
        "status": workflow.status,
        "created_at": workflow.created_at
    }