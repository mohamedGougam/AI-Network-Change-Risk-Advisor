from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class RiskEngineBase(ABC):
    @abstractmethod
    def calculate_risk(self, change_request: dict[str, Any], graph_context: dict[str, Any]) -> dict[str, Any]:
        raise NotImplementedError


class RuleBasedRiskEngine(RiskEngineBase):
    WEIGHTS = {
        "historical_failures": 30,
        "service_criticality": 25,
        "dependency_depth": 20,
        "incident_frequency": 15,
        "rollback_complexity": 10,
    }

    def calculate_risk(self, change_request: dict[str, Any], graph_context: dict[str, Any]) -> dict[str, Any]:
        service = graph_context.get("service") or {}
        dependencies = graph_context.get("dependencies") or []
        impacted_services = graph_context.get("impacted_services") or []
        incidents = graph_context.get("incidents") or []
        related_changes = graph_context.get("related_changes") or []

        historical_failures = min(len(incidents), 5)
        criticality_score = self._criticality_score(service.get("criticality"))
        dependency_depth = min(len(dependencies) + len(impacted_services), 5)
        incident_frequency = min(len(incidents), 5)
        rollback_complexity = 1 if change_request.get("rollback_required") else 0

        scoring_breakdown = {
            "historical_failures": historical_failures * (self.WEIGHTS["historical_failures"] / 5),
            "service_criticality": criticality_score * (self.WEIGHTS["service_criticality"] / 100),
            "dependency_depth": dependency_depth * (self.WEIGHTS["dependency_depth"] / 5),
            "incident_frequency": incident_frequency * (self.WEIGHTS["incident_frequency"] / 5),
            "rollback_complexity": rollback_complexity * self.WEIGHTS["rollback_complexity"],
        }

        risk_score = int(round(sum(scoring_breakdown.values())))
        risk_score = max(0, min(100, risk_score))
        risk_level = self._risk_level(risk_score)

        reasons = []
        if historical_failures > 0:
            reasons.append("Recent incidents increase risk")
        if criticality_score >= 70:
            reasons.append("Service criticality is high")
        if dependency_depth >= 2:
            reasons.append("The service has meaningful dependency breadth")
        if incident_frequency >= 2:
            reasons.append("Incident frequency is elevated")
        if rollback_complexity:
            reasons.append("Rollback is required for this change")
        if not reasons:
            reasons.append("No major risk indicators were detected")

        return {
            "risk_score": risk_score,
            "risk_level": risk_level,
            "reasons": reasons,
            "scoring_breakdown": {key: round(value, 2) for key, value in scoring_breakdown.items()},
        }

    def _criticality_score(self, criticality: str | None) -> int:
        mapping = {
            "Critical": 100,
            "High": 75,
            "Medium": 45,
            "Low": 20,
        }
        return mapping.get((criticality or "").strip(), 40)

    def _risk_level(self, risk_score: int) -> str:
        if risk_score <= 39:
            return "Low"
        if risk_score <= 69:
            return "Medium"
        return "High"
