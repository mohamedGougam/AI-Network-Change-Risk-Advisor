from __future__ import annotations

from typing import Any

from backend.graph.neo4j_client import Neo4jClient


class GraphService:
    def __init__(self, client: Neo4jClient | None = None) -> None:
        self.client = client or Neo4jClient()

    def get_service(self, service_name: str) -> dict[str, Any] | None:
        query = """
        MATCH (s:Service {name: $service_name})
        RETURN s { .name, .criticality, .domain } AS service
        """
        results = self.client.run_query(query, {"service_name": service_name})
        if not results:
            return None
        return results[0]["service"]

    def get_dependencies(self, service_name: str) -> list[dict[str, Any]]:
        query = """
        MATCH (s:Service {name: $service_name})-[:DEPENDS_ON]->(d:Service)
        RETURN d { .name, .criticality, .domain } AS dependency
        ORDER BY dependency.name
        """
        results = self.client.run_query(query, {"service_name": service_name})
        return [row["dependency"] for row in results]

    def get_impacted_services(self, service_name: str) -> list[dict[str, Any]]:
        query = """
        MATCH (s:Service {name: $service_name})<-[:DEPENDS_ON]-(impacted:Service)
        RETURN impacted { .name, .criticality, .domain } AS impacted_service
        ORDER BY impacted_service.name
        """
        results = self.client.run_query(query, {"service_name": service_name})
        return [row["impacted_service"] for row in results]

    def get_incidents(self, service_name: str) -> list[dict[str, Any]]:
        query = """
        MATCH (s:Service {name: $service_name})<-[:AFFECTED]-(i:Incident)
        RETURN i { .incident_id, .title, .severity, .caused_by_change } AS incident
        ORDER BY incident.severity DESC, incident.incident_id
        """
        results = self.client.run_query(query, {"service_name": service_name})
        return [row["incident"] for row in results]

    def get_owner(self, service_name: str) -> dict[str, Any] | None:
        query = """
        MATCH (s:Service {name: $service_name})<-[:OWNS]-(t:Team)
        RETURN t { .name, .domain } AS team
        LIMIT 1
        """
        results = self.client.run_query(query, {"service_name": service_name})
        if not results:
            return None
        return results[0]["team"]

    def get_related_changes(self, service_name: str) -> list[dict[str, Any]]:
        query = """
        MATCH (s:Service {name: $service_name})<-[:MODIFIES]-(c:Change)
        RETURN c { .change_id, .title, .status, .rollback_required, .change_type } AS change
        ORDER BY change.change_id
        """
        results = self.client.run_query(query, {"service_name": service_name})
        return [row["change"] for row in results]

    def get_service_context(self, service_name: str) -> dict[str, Any]:
        return {
            "service": self.get_service(service_name),
            "dependencies": self.get_dependencies(service_name),
            "impacted_services": self.get_impacted_services(service_name),
            "incidents": self.get_incidents(service_name),
            "owner": self.get_owner(service_name),
            "related_changes": self.get_related_changes(service_name),
        }

    def close(self) -> None:
        self.client.close()
