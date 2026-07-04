from fastapi import APIRouter

from backend.api.schemas import ChangeAnalysisRequest, ChangeAnalysisResponse
from backend.services.change_analysis import ChangeAnalysisService

router = APIRouter(tags=["core"])
change_analysis_service = ChangeAnalysisService()


@router.get("/")
def root() -> dict[str, str]:
    return {"application": "AI Network Change Risk Advisor", "status": "running"}


@router.post("/analyze-change", response_model=ChangeAnalysisResponse)
def analyze_change(change_request: ChangeAnalysisRequest) -> ChangeAnalysisResponse:
    return change_analysis_service.analyze(change_request)


@router.get("/api/v1/status")
def get_status() -> dict[str, str]:
    return {"status": "ready"}
