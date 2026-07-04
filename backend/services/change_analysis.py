from backend.api.schemas import ChangeAnalysisRequest, ChangeAnalysisResponse


class ChangeAnalysisService:
    @staticmethod
    def analyze(change_request: ChangeAnalysisRequest) -> ChangeAnalysisResponse:
        return ChangeAnalysisResponse(
            risk_score=72,
            risk_level="Medium",
            summary="Mock analysis result",
        )
