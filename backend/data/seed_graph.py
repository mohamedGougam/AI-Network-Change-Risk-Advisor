import logging
from typing import Any

from backend.graph.neo4j_client import Neo4jClient

logger = logging.getLogger(__name__)

SERVICES = [
    {"name": "Identity Service", "criticality": "High", "domain": "Identity"},
    {"name": "Customer Portal", "criticality": "High", "domain": "Customer Experience"},
    {"name": "Billing API", "criticality": "High", "domain": "Billing"},
    {"name": "Fiber Provisioning", "criticality": "Critical", "domain": "Provisioning"},
    {"name": "5G Core", "criticality": "Critical", "domain": "Core Network"},
    {"name": "Order Management", "criticality": "High", "domain": "Operations"},
    {"name": "Network Inventory", "criticality": "High", "domain": "Inventory"},
    {"name": "Authentication Gateway", "criticality": "High", "domain": "Security"},
    {"name": "Mobile App Backend", "criticality": "Medium", "domain": "Mobile"},
    {"name": "CRM Integration API", "criticality": "Medium", "domain": "CRM"},
    {"name": "OSS Platform", "criticality": "High", "domain": "Operations"},
    {"name": "BSS Platform", "criticality": "High", "domain": "Billing"},
    {"name": "Network Monitoring", "criticality": "High", "domain": "Operations"},
    {"name": "Provisioning Engine", "criticality": "Critical", "domain": "Provisioning"},
    {"name": "Payment Service", "criticality": "High", "domain": "Payments"},
]

CHANGES = [
    {"change_id": "CHG-1001", "title": "Upgrade identity token validation", "status": "Planned", "rollback_required": True, "change_type": "Software"},
    {"change_id": "CHG-1002", "title": "Deploy customer portal cache policy", "status": "Approved", "rollback_required": True, "change_type": "Configuration"},
    {"change_id": "CHG-1003", "title": "Patch billing API rate limits", "status": "Completed", "rollback_required": False, "change_type": "Software"},
    {"change_id": "CHG-1004", "title": "Reconfigure fiber provisioning workflow", "status": "Planned", "rollback_required": True, "change_type": "Configuration"},
    {"change_id": "CHG-1005", "title": "5G core session failover update", "status": "In Progress", "rollback_required": True, "change_type": "Software"},
    {"change_id": "CHG-1006", "title": "Order management API schema rollout", "status": "Approved", "rollback_required": False, "change_type": "Software"},
    {"change_id": "CHG-1007", "title": "Inventory sync connector refresh", "status": "Planned", "rollback_required": True, "change_type": "Infrastructure"},
    {"change_id": "CHG-1008", "title": "Authentication gateway certificate rotation", "status": "Completed", "rollback_required": True, "change_type": "Security"},
    {"change_id": "CHG-1009", "title": "Mobile app backend feature flag update", "status": "Planned", "rollback_required": False, "change_type": "Configuration"},
    {"change_id": "CHG-1010", "title": "CRM integration payload mapping update", "status": "Approved", "rollback_required": False, "change_type": "Software"},
    {"change_id": "CHG-1011", "title": "OSS platform monitoring threshold tuning", "status": "Planned", "rollback_required": False, "change_type": "Configuration"},
    {"change_id": "CHG-1012", "title": "BSS platform billing cycle refresh", "status": "Completed", "rollback_required": True, "change_type": "Infrastructure"},
    {"change_id": "CHG-1013", "title": "Network monitoring alert aggregation change", "status": "In Progress", "rollback_required": False, "change_type": "Software"},
    {"change_id": "CHG-1014", "title": "Provisioning engine queue prioritization", "status": "Approved", "rollback_required": True, "change_type": "Configuration"},
    {"change_id": "CHG-1015", "title": "Payment service fraud rule update", "status": "Planned", "rollback_required": True, "change_type": "Software"},
    {"change_id": "CHG-1016", "title": "Identity service onboarding workflow patch", "status": "Completed", "rollback_required": False, "change_type": "Software"},
    {"change_id": "CHG-1017", "title": "Portal resiliency failover adjustment", "status": "Approved", "rollback_required": True, "change_type": "Configuration"},
    {"change_id": "CHG-1018", "title": "Billing API audit logging update", "status": "Planned", "rollback_required": False, "change_type": "Software"},
    {"change_id": "CHG-1019", "title": "Inventory topology synchronization fix", "status": "In Progress", "rollback_required": True, "change_type": "Infrastructure"},
    {"change_id": "CHG-1020", "title": "Provisioning engine API retry policy change", "status": "Approved", "rollback_required": True, "change_type": "Configuration"},
]

INCIDENTS = [
    {"incident_id": "INC-2001", "title": "Authentication latency spike", "severity": "High", "caused_by_change": "CHG-1001"},
    {"incident_id": "INC-2002", "title": "Billing API timeout burst", "severity": "High", "caused_by_change": "CHG-1003"},
    {"incident_id": "INC-2003", "title": "Customer portal login failure", "severity": "Critical", "caused_by_change": "CHG-1002"},
    {"incident_id": "INC-2004", "title": "Provisioning queue backlog", "severity": "High", "caused_by_change": "CHG-1004"},
    {"incident_id": "INC-2005", "title": "5G core session drops", "severity": "Critical", "caused_by_change": "CHG-1005"},
    {"incident_id": "INC-2006", "title": "Order sync delay", "severity": "Medium", "caused_by_change": "CHG-1006"},
    {"incident_id": "INC-2007", "title": "Inventory export mismatch", "severity": "Medium", "caused_by_change": "CHG-1007"},
    {"incident_id": "INC-2008", "title": "Certificate validation outage", "severity": "Critical", "caused_by_change": "CHG-1008"},
    {"incident_id": "INC-2009", "title": "Mobile app checkout error", "severity": "High", "caused_by_change": "CHG-1009"},
    {"incident_id": "INC-2010", "title": "CRM sync timeout", "severity": "Medium", "caused_by_change": "CHG-1010"},
    {"incident_id": "INC-2011", "title": "OSS monitoring data gap", "severity": "Medium", "caused_by_change": None},
    {"incident_id": "INC-2012", "title": "BSS invoice generation delay", "severity": "High", "caused_by_change": "CHG-1012"},
    {"incident_id": "INC-2013", "title": "Alert flood in network monitoring", "severity": "Medium", "caused_by_change": "CHG-1013"},
    {"incident_id": "INC-2014", "title": "Provisioning retries failed", "severity": "High", "caused_by_change": "CHG-1014"},
    {"incident_id": "INC-2015", "title": "Payment authorization error", "severity": "High", "caused_by_change": "CHG-1015"},
]

TEAMS = [
    {"name": "Identity Platform Team", "domain": "Identity"},
    {"name": "Customer Experience Team", "domain": "Customer Experience"},
    {"name": "Billing Operations Team", "domain": "Billing"},
    {"name": "Core Network Team", "domain": "Core Network"},
    {"name": "Provisioning Engineering Team", "domain": "Provisioning"},
    {"name": "Platform Reliability Team", "domain": "Operations"},
]

SERVICE_DEPENDENCIES = [
    ("Identity Service", "Authentication Gateway"),
    ("Customer Portal", "Identity Service"),
    ("Billing API", "Payment Service"),
    ("Fiber Provisioning", "Provisioning Engine"),
    ("5G Core", "Network Monitoring"),
    ("Order Management", "CRM Integration API"),
    ("Order Management", "Billing API"),
    ("Network Inventory", "OSS Platform"),
    ("Mobile App Backend", "Customer Portal"),
    ("Mobile App Backend", "Authentication Gateway"),
    ("OSS Platform", "Network Monitoring"),
    ("BSS Platform", "Billing API"),
    ("BSS Platform", "Payment Service"),
]

CHANGE_MODIFICATIONS = [
    ("CHG-1001", "Identity Service"),
    ("CHG-1002", "Customer Portal"),
    ("CHG-1003", "Billing API"),
    ("CHG-1004", "Fiber Provisioning"),
    ("CHG-1005", "5G Core"),
    ("CHG-1006", "Order Management"),
    ("CHG-1007", "Network Inventory"),
    ("CHG-1008", "Authentication Gateway"),
    ("CHG-1009", "Mobile App Backend"),
    ("CHG-1010", "CRM Integration API"),
    ("CHG-1011", "OSS Platform"),
    ("CHG-1012", "BSS Platform"),
    ("CHG-1013", "Network Monitoring"),
    ("CHG-1014", "Provisioning Engine"),
    ("CHG-1015", "Payment Service"),
    ("CHG-1016", "Identity Service"),
    ("CHG-1017", "Customer Portal"),
    ("CHG-1018", "Billing API"),
    ("CHG-1019", "Network Inventory"),
    ("CHG-1020", "Provisioning Engine"),
]

INCIDENT_AFFECTS = [
    ("INC-2001", "Identity Service"),
    ("INC-2002", "Billing API"),
    ("INC-2003", "Customer Portal"),
    ("INC-2004", "Fiber Provisioning"),
    ("INC-2005", "5G Core"),
    ("INC-2006", "Order Management"),
    ("INC-2007", "Network Inventory"),
    ("INC-2008", "Authentication Gateway"),
    ("INC-2009", "Mobile App Backend"),
    ("INC-2010", "CRM Integration API"),
    ("INC-2011", "OSS Platform"),
    ("INC-2012", "BSS Platform"),
    ("INC-2013", "Network Monitoring"),
    ("INC-2014", "Provisioning Engine"),
    ("INC-2015", "Payment Service"),
]

TEAM_OWNS = [
    ("Identity Platform Team", "Identity Service"),
    ("Identity Platform Team", "Authentication Gateway"),
    ("Customer Experience Team", "Customer Portal"),
    ("Customer Experience Team", "Mobile App Backend"),
    ("Billing Operations Team", "Billing API"),
    ("Billing Operations Team", "BSS Platform"),
    ("Billing Operations Team", "Payment Service"),
    ("Core Network Team", "5G Core"),
    ("Core Network Team", "Network Monitoring"),
    ("Provisioning Engineering Team", "Fiber Provisioning"),
    ("Provisioning Engineering Team", "Provisioning Engine"),
    ("Provisioning Engineering Team", "Order Management"),
    ("Platform Reliability Team", "OSS Platform"),
    ("Platform Reliability Team", "Network Inventory"),
    ("Platform Reliability Team", "CRM Integration API"),
]


def seed_graph(client: Neo4jClient) -> None:
    logger.info("Seeding telecom graph data")

    for service in SERVICES:
        client.run_query(
            """
            MERGE (s:Service {name: $name})
            SET s.criticality = $criticality,
                s.domain = $domain
            """,
            parameters=service,
        )

    for change in CHANGES:
        client.run_query(
            """
            MERGE (c:Change {change_id: $change_id})
            SET c.title = $title,
                c.status = $status,
                c.rollback_required = $rollback_required,
                c.change_type = $change_type
            """,
            parameters=change,
        )

    for incident in INCIDENTS:
        client.run_query(
            """
            MERGE (i:Incident {incident_id: $incident_id})
            SET i.title = $title,
                i.severity = $severity,
                i.caused_by_change = $caused_by_change
            """,
            parameters=incident,
        )

    for team in TEAMS:
        client.run_query(
            """
            MERGE (t:Team {name: $name})
            SET t.domain = $domain
            """,
            parameters=team,
        )

    for source_name, target_name in SERVICE_DEPENDENCIES:
        client.run_query(
            """
            MATCH (source:Service {name: $source_name})
            MATCH (target:Service {name: $target_name})
            MERGE (source)-[:DEPENDS_ON]->(target)
            """,
            parameters={"source_name": source_name, "target_name": target_name},
        )

    for change_id, service_name in CHANGE_MODIFICATIONS:
        client.run_query(
            """
            MATCH (change:Change {change_id: $change_id})
            MATCH (service:Service {name: $service_name})
            MERGE (change)-[:MODIFIES]->(service)
            """,
            parameters={"change_id": change_id, "service_name": service_name},
        )

    for incident_id, service_name in INCIDENT_AFFECTS:
        client.run_query(
            """
            MATCH (incident:Incident {incident_id: $incident_id})
            MATCH (service:Service {name: $service_name})
            MERGE (incident)-[:AFFECTED]->(service)
            """,
            parameters={"incident_id": incident_id, "service_name": service_name},
        )

    for team_name, service_name in TEAM_OWNS:
        client.run_query(
            """
            MATCH (team:Team {name: $team_name})
            MATCH (service:Service {name: $service_name})
            MERGE (team)-[:OWNS]->(service)
            """,
            parameters={"team_name": team_name, "service_name": service_name},
        )

    logger.info("Telecom graph data seed completed")


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    client = Neo4jClient()
    try:
        seed_graph(client)
    finally:
        client.close()


if __name__ == "__main__":
    main()
