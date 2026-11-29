"""
Deterministic Cypher Query Builder for Neo4j Labeled Property Graph.
Ensures idempotency using MERGE statements with deterministic property mapping.
"""

from typing import List, Dict, Any, Tuple
from .models import GraphNode, GraphEdge, CypherStatement


class CypherBuilder:
    """Builds deterministic, idempotent Cypher statements for Neo4j."""

    @staticmethod
    def build_node_merge(node: GraphNode) -> CypherStatement:
        """
        Generates an idempotent MERGE statement for a node.
        Uses primary label and sets secondary labels and properties deterministically.
        """
        sorted_labels = sorted(list(node.labels))
        primary_label = sorted_labels[0] if sorted_labels else "Node"
        additional_labels = sorted_labels[1:]

        # Clean properties for Neo4j (exclude None, ensure types)
        clean_props = {k: v for k, v in sorted(node.properties.items()) if v is not None}
        clean_props["id"] = node.id

        set_labels_clause = ""
        if additional_labels:
            labels_str = ":".join(additional_labels)
            set_labels_clause = f" SET n:{labels_str}"

        query = (
            f"MERGE (n:{primary_label} {{id: $id}})\n"
            f"ON CREATE SET n += $props{set_labels_clause}\n"
            f"ON MATCH SET n += $props{set_labels_clause};"
        )

        return CypherStatement(
            query=query,
            params={"id": node.id, "props": clean_props},
            description=f"Merge node {primary_label} ({node.id})"
        )

    @staticmethod
    def build_edge_merge(edge: GraphEdge) -> CypherStatement:
        """
        Generates an idempotent MERGE statement for a relationship between two nodes.
        """
        clean_props = {k: v for k, v in sorted(edge.properties.items()) if v is not None}

        query = (
            f"MATCH (s:{edge.source_label} {{id: $source_id}})\n"
            f"MATCH (t:{edge.target_label} {{id: $target_id}})\n"
            f"MERGE (s)-[r:{edge.rel_type}]->(t)\n"
            f"ON CREATE SET r += $props\n"
            f"ON MATCH SET r += $props;"
        )

        return CypherStatement(
            query=query,
            params={
                "source_id": edge.source_id,
                "target_id": edge.target_id,
                "props": clean_props
            },
            description=f"Merge edge ({edge.source_label})-[{edge.rel_type}]->({edge.target_label})"
        )

    @classmethod
    def build_batch(cls, nodes: List[GraphNode], edges: List[GraphEdge]) -> List[CypherStatement]:
        """
        Deterministically builds a sorted list of Cypher statements:
        1. All nodes (sorted by primary label, then id)
        2. All edges (sorted by source_id, rel_type, target_id)
        """
        statements: List[CypherStatement] = []

        # Sort nodes deterministically
        sorted_nodes = sorted(nodes, key=lambda n: (sorted(list(n.labels))[0] if n.labels else "", n.id))
        for n in sorted_nodes:
            statements.append(cls.build_node_merge(n))

        # Sort edges deterministically
        sorted_edges = sorted(edges, key=lambda e: (e.source_id, e.rel_type, e.target_id))
        for e in sorted_edges:
            statements.append(cls.build_edge_merge(e))

        return statements

    @classmethod
    def to_cypher_script(cls, statements: List[CypherStatement], ddl_statements: List[str] = None) -> str:
        """
        Exports statements as a runnable Cypher script string (.cypher format).
        """
        lines: List[str] = [
            "// ===========================================================================",
            "// AUTO-GENERATED DETERMINISTIC CYPHER SCRIPT FOR NEO4J (LABELED PROPERTY GRAPH)",
            "// ===========================================================================\n"
        ]

        if ddl_statements:
            lines.append("// --- 1. CONSTRAINTS & INDEXES ---")
            for stmt in ddl_statements:
                lines.append(stmt)
            lines.append("")

        lines.append("// --- 2. GRAPH DATA (MERGE STATEMENTS) ---")
        for stmt in statements:
            if stmt.description:
                lines.append(f"// {stmt.description}")
            # Format params inline or print query
            # For pure runnable Cypher scripts, format params inline for portability
            inline_query = cls._inline_params(stmt.query, stmt.params)
            lines.append(inline_query)
            lines.append("")

        return "\n".join(lines)

    @staticmethod
    def _inline_params(query: str, params: Dict[str, Any]) -> str:
        """Safely inlines simple parameters for standalone Cypher script export."""
        res = query
        if "id" in params:
            val = str(params["id"]).replace("'", "\\'")
            res = res.replace("$id", f"'{val}'")
        if "source_id" in params:
            val = str(params["source_id"]).replace("'", "\\'")
            res = res.replace("$source_id", f"'{val}'")
        if "target_id" in params:
            val = str(params["target_id"]).replace("'", "\\'")
            res = res.replace("$target_id", f"'{val}'")
        if "props" in params:
            import json
            props_json = json.dumps(params["props"])
            res = res.replace("$props", props_json)
        return res
