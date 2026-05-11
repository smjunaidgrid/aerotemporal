from pydantic import BaseModel


class CreateWorkflowRequest(BaseModel):

    status: str