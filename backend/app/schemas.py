from pydantic import BaseModel, Field


class ProcessResponse(BaseModel):
    job_id: str = Field(..., description="Background job identifier")
    status: str = Field(default="queued")


class JobStatusResponse(BaseModel):
    job_id: str
    status: str
    output_url: str | None = None
    detail: str | None = None
