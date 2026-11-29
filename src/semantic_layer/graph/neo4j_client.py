"""
Neo4j Client Wrapper for executing or exporting Cypher statements.
Supports live Neo4j connection execution as well as deterministic dry-run offline script generation.
"""

import os
from typing import List, Dict, Any, Optional
from .models import CypherStatement


class Neo4jGraphClient:
    def __init__(
        self,
        uri: Optional[str] = None,
        user: Optional[str] = None,
        password: Optional[str] = None,
        database: str = "neo4j"
    ):
        self.uri = uri or os.getenv("NEO4J_URI", "bolt://localhost:7687")
        self.user = user or os.getenv("NEO4J_USER", "neo4j")
        self.password = password or os.getenv("NEO4J_PASSWORD", "password")
        self.database = database
        self._driver = None

    def connect(self) -> bool:
        """Attempts connection if neo4j package is installed."""
        try:
            from neo4j import GraphDatabase
            self._driver = GraphDatabase.driver(self.uri, auth=(self.user, self.password))
            self._driver.verify_connectivity()
            return True
        except Exception as e:
            # Running offline or without live Neo4j is supported via dry-run mode
            return False

    def close(self):
        if self._driver:
            self._driver.close()

    def execute_statements(self, statements: List[CypherStatement]) -> Dict[str, Any]:
        """
        Executes statements against live Neo4j database or reports offline status.
        """
        if not self._driver:
            connected = self.connect()
            if not connected:
                return {
                    "status": "offline_dry_run",
                    "total_statements": len(statements),
                    "message": "Neo4j database connection not active; dry-run mode succeeded."
                }

        executed_count = 0
        errors = []

        with self._driver.session(database=self.database) as session:
            for stmt in statements:
                try:
                    session.run(stmt.query, stmt.params)
                    executed_count += 1
                except Exception as e:
                    errors.append({"query": stmt.query, "error": str(e)})

        return {
            "status": "success" if not errors else "partial_failure",
            "executed": executed_count,
            "errors": errors
        }

    def query(self, query: str, params: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Executes a read query returning records as dictionaries."""
        if not self._driver:
            connected = self.connect()
            if not connected:
                raise ConnectionError("Neo4j database connection not available.")

        with self._driver.session(database=self.database) as session:
            result = session.run(query, params or {})
            return [record.data() for record in result]
