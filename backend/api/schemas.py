from pydantic import BaseModel, Field


class ChangeAnalysisRequest(BaseModel):
    change_title: str = Field(..., min_length=1, max_length=200)
    change_description: str = Field(..., min_length=1)
    affected_service: str = Field(..., min_length=1, max_length=100)
    change_type: str = Field(..., min_length=1, max_length=100)


class ChangeAnalysisResponse(BaseModel):
    risk_score: int
    risk_level: str
    summary: str
