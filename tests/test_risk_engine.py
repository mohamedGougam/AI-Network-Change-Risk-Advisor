from backend.services.risk_engine import RuleBasedRiskEngine


def test_rule_based_engine_returns_structured_risk_result() -> None:
    engine = RuleBasedRiskEngine()
    change_request = {
        "change_title": "Router firmware update",
        "change_description": "Upgrade edge routers before maintenance window",
        "affected_service": "Identity Service",
        "change_type": "Maintenance",
        "rollback_required": True,
    }
    graph_context = {
        "service": {"name": "Identity Service", "criticality": "Critical", "domain": "Identity"},
        "dependencies": [{"name": "Authentication Gateway"}],
        "impacted_services": [{"name": "Customer Portal"}],
        "incidents": [{"severity": "High"}, {"severity": "High"}],
        "owner": {"name": "Identity Platform Team", "domain": "Identity"},
        "related_changes": [{"change_id": "CHG-1001"}, {"change_id": "CHG-1016"}],
    }

    result = engine.calculate_risk(change_request, graph_context)

    assert 0 <= result["risk_score"] <= 100
    assert result["risk_level"] in {"Low", "Medium", "High"}
    assert isinstance(result["reasons"], list)
    assert "historical_failures" in result["scoring_breakdown"]
    assert "service_criticality" in result["scoring_breakdown"]
