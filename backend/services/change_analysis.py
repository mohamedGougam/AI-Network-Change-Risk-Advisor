from backend.api.schemas import ChangeAnalysisRequest, ChangeAnalysisResponse
from backend.services.graph_service import GraphService
from backend.services.risk_engine import RuleBasedRiskEngine


class ChangeAnalysisService:
    def __init__(self, graph_service: GraphService | None = None, risk_engine: RuleBasedRiskEngine | None = None) -> None:
        self.graph_service = graph_service or GraphService()
        self.risk_engine = risk_engine or RuleBasedRiskEngine()

    def analyze(self, change_request: ChangeAnalysisRequest) -> ChangeAnalysisResponse:
        graph_context = self.graph_service.get_service_context(change_request.affected_service)
        risk_result = self.risk_engine.calculate_risk(
            {
                "change_title": change_request.change_title,
                "change_description": change_request.change_description,
                "affected_service": change_request.affected_service,
                "change_type": change_request.change_type,
                "rollback_required": False,
            },
            graph_context,
        )

        summary = (
            f"Risk assessment for {change_request.affected_service}: "
            f"{risk_result['risk_level']} risk based on service context and historical signals."
        )

        return ChangeAnalysisResponse(
            risk_score=risk_result["risk_score"],
            risk_level=risk_result["risk_level"],
            summary=summary,
        )
