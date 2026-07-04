import logging
import os
from typing import Any

from neo4j import GraphDatabase
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)


class Neo4jClient:
    def __init__(self) -> None:
        self.uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
        self.username = os.getenv("NEO4J_USERNAME", "neo4j")
        self.password = os.getenv("NEO4J_PASSWORD", "password")
        self._driver = None

        self._driver = self._create_driver()

    def _create_driver(self):
        try:
            driver = GraphDatabase.driver(
                self.uri,
                auth=(self.username, self.password),
            )
            driver.verify_connectivity()
            logger.info("Connected to Neo4j at %s", self.uri)
            return driver
        except Exception as exc:  # pragma: no cover - defensive logging
            logger.exception("Failed to connect to Neo4j at %s: %s", self.uri, exc)
            raise

    def run_query(self, query: str, parameters: dict[str, Any] | None = None) -> list[dict[str, Any]]:
        if self._driver is None:
            raise RuntimeError("Neo4j driver is not initialized")

        try:
            with self._driver.session() as session:
                result = session.run(query, parameters or {})
                return [dict(record) for record in result]
        except Exception as exc:  # pragma: no cover - defensive logging
            logger.exception("Neo4j query failed: %s", exc)
            raise

    def close(self) -> None:
        if self._driver is not None:
            self._driver.close()
            logger.info("Closed Neo4j driver")
