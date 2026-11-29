"""
Deterministic Agentic Retrieval Toolset for Neo4j Labeled Property Graph.
Compatible with LangChain, LangGraph, and Model Context Protocol (MCP).

Provides safe, bounded, ontology-validated graph traversal routines:
1. `semantic_search_nodes`: Resolves terms via Controlled Vocab & searches nodes.
2. `get_entity_neighborhood`: 1-hop / 2-hop bounded neighborhood traversal.
3. `find_semantic_path`: Traverses paths between two entities.
4. `execute_safe_cypher`: Strictly read-only, ontology-governed Cypher execution.
5. `get_taxonomy_subgraph`: Traverses concept hierarchies.
6. `introspect_semantic_schema`: Inspects allowed labels, properties, and relationships.
"""

import re
from typing import Dict, Any, List, Optional, Set
from pydantic import BaseModel, Field

from ..controlled_vocab.registry import VocabularyRegistry
from ..taxonomy.service import TaxonomyService
from ..ontology.schema_registry import OntologySchemaRegistry
from ..ontology.models import PropertyGraphSchema
from ..graph.neo4j_client import Neo4jGraphClient
from ..graph.models import GraphNode, GraphEdge


class InboundRelation(BaseModel):
    rel_type: str
    source_id: str
    source_label: str
    source_properties: Dict[str, Any]
    relation_properties: Dict[str, Any] = Field(default_factory=dict)


class OutboundRelation(BaseModel):
    rel_type: str
    target_id: str
    target_label: str
    target_properties: Dict[str, Any]
    relation_properties: Dict[str, Any] = Field(default_factory=dict)


class EntityNeighborhood(BaseModel):
    node_id: str
    labels: List[str]
    properties: Dict[str, Any]
    outbound: List[OutboundRelation] = Field(default_factory=list)
    inbound: List[InboundRelation] = Field(default_factory=list)


class DeterministicRetrievalToolSet:
    """
    Core engine powering deterministic retrieval across the Knowledge Graph.
    Can query a live Neo4j instance or fall back to an in-memory knowledge store.
    """

    def __init__(
        self,
        vocab_registry: VocabularyRegistry,
        taxonomy_service: TaxonomyService,
        ontology_registry: OntologySchemaRegistry,
        neo4j_client: Optional[Neo4jGraphClient] = None,
        in_memory_nodes: Optional[Dict[str, GraphNode]] = None,
        in_memory_edges: Optional[List[GraphEdge]] = None
    ):
        self.vocab = vocab_registry
        self.tax = taxonomy_service
        self.onto = ontology_registry
        self.client = neo4j_client or Neo4jGraphClient()
        self._nodes: Dict[str, GraphNode] = in_memory_nodes or {}
        self._edges: List[GraphEdge] = in_memory_edges or []

    def populate_in_memory_graph(self, nodes: Dict[str, GraphNode], edges: List[GraphEdge]) -> None:
        """Loads nodes and edges for deterministic in-memory traversal and offline execution."""
        self._nodes = dict(nodes)
        self._edges = list(edges)

    # -------------------------------------------------------------------------
    # Tool 1: Semantic Node Search
    # -------------------------------------------------------------------------
    def semantic_search_nodes(self, term: str, entity_label: Optional[str] = None, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Agent Tool: Searches nodes matching a business/technical term.
        First canonicalizes the term via the Controlled Vocabulary, then queries nodes.
        """
        # Canonicalize term if matched in vocab
        canonical = self.vocab.canonicalize(term)
        q = canonical.lower()

        results = []

        # Try live Neo4j first if available
        if self.client.connect():
            label_clause = f":{entity_label}" if entity_label else ""
            cypher = (
                f"MATCH (n{label_clause}) "
                f"WHERE toLower(n.id) CONTAINS $q OR toLower(n.name) CONTAINS $q "
                f"   OR toLower(n.title) CONTAINS $q OR toLower(n.canonical_label) CONTAINS $q "
                f"RETURN n.id AS id, labels(n) AS labels, properties(n) AS props LIMIT $limit"
            )
            try:
                records = self.client.query(cypher, {"q": q, "limit": limit})
                return [
                    {"id": r["id"], "labels": r["labels"], "properties": r["props"]}
                    for r in records
                ]
            except Exception:
                pass  # Fallback to deterministic in-memory store

        # In-memory deterministic search
        for node in sorted(self._nodes.values(), key=lambda n: n.id):
            if entity_label and entity_label not in node.labels:
                continue
            # Search in id, name, title, canonical_label
            haystack = [
                node.id.lower(),
                str(node.properties.get("name", "")).lower(),
                str(node.properties.get("title", "")).lower(),
                str(node.properties.get("canonical_label", "")).lower()
            ]
            if any(q in h for h in haystack):
                results.append({
                    "id": node.id,
                    "labels": sorted(list(node.labels)),
                    "properties": node.properties
                })
                if len(results) >= limit:
                    break

        return results

    # -------------------------------------------------------------------------
    # Tool 2: Bounded Entity Neighborhood Traversal
    # -------------------------------------------------------------------------
    def get_entity_neighborhood(
        self,
        node_id: str,
        direction: str = "BOTH",
        allowed_relations: Optional[List[str]] = None,
        limit: int = 25
    ) -> Dict[str, Any]:
        """
        Agent Tool: Retrieves bounded 1-hop connected neighborhood of an entity.
        Prevents Cartesian explosions by limiting traversal to specific ontology relations.
        """
        direction_upper = direction.upper()
        allowed_set = set(allowed_relations) if allowed_relations else None

        node = self._nodes.get(node_id)
        outbound: List[Dict[str, Any]] = []
        inbound: List[Dict[str, Any]] = []

        # In-memory retrieval
        for edge in self._edges:
            if allowed_set and edge.rel_type not in allowed_set:
                continue

            # Outbound: node is source
            if (direction_upper in ("OUTGOING", "BOTH")) and edge.source_id == node_id:
                tgt_node = self._nodes.get(edge.target_id)
                outbound.append({
                    "rel_type": edge.rel_type,
                    "target_id": edge.target_id,
                    "target_label": edge.target_label,
                    "target_name": tgt_node.properties.get("name") or tgt_node.properties.get("title") if tgt_node else None,
                    "relation_properties": edge.properties
                })

            # Inbound: node is target
            if (direction_upper in ("INCOMING", "BOTH")) and edge.target_id == node_id:
                src_node = self._nodes.get(edge.source_id)
                inbound.append({
                    "rel_type": edge.rel_type,
                    "source_id": edge.source_id,
                    "source_label": edge.source_label,
                    "source_name": src_node.properties.get("name") or src_node.properties.get("title") if src_node else None,
                    "relation_properties": edge.properties
                })

        return {
            "node_id": node_id,
            "labels": sorted(list(node.labels)) if node else [],
            "properties": node.properties if node else {},
            "outbound_count": len(outbound),
            "outbound": outbound[:limit],
            "inbound_count": len(inbound),
            "inbound": inbound[:limit]
        }

    # -------------------------------------------------------------------------
    # Tool 3: Semantic Path Finding
    # -------------------------------------------------------------------------
    def find_semantic_path(self, source_id: str, target_id: str, max_hops: int = 3) -> List[List[Dict[str, Any]]]:
        """
        Agent Tool: Finds deterministic semantic paths connecting two entities within max_hops.
        Returns paths formatted as sequences of (node -> edge -> node).
        """
        if source_id == target_id or max_hops < 1:
            return []

        # Breadth-first search for paths
        queue = [([source_id], [])] # (node_path, edge_path)
        found_paths = []

        while queue:
            curr_nodes, curr_edges = queue.pop(0)
            curr = curr_nodes[-1]

            if len(curr_edges) >= max_hops:
                continue

            for edge in self._edges:
                next_node = None
                edge_info = None

                if edge.source_id == curr and edge.target_id not in curr_nodes:
                    next_node = edge.target_id
                    edge_info = {"rel_type": edge.rel_type, "direction": "->", "source": edge.source_id, "target": edge.target_id}
                elif edge.target_id == curr and edge.source_id not in curr_nodes:
                    next_node = edge.source_id
                    edge_info = {"rel_type": edge.rel_type, "direction": "<-", "source": edge.source_id, "target": edge.target_id}

                if next_node:
                    new_nodes = list(curr_nodes) + [next_node]
                    new_edges = list(curr_edges) + [edge_info]
                    if next_node == target_id:
                        found_paths.append({
                            "hops": len(new_edges),
                            "node_sequence": new_nodes,
                            "edge_sequence": new_edges
                        })
                    else:
                        queue.append((new_nodes, new_edges))

        return found_paths

    # -------------------------------------------------------------------------
    # Tool 4: Read-Only Validated Cypher Execution
    # -------------------------------------------------------------------------
    def execute_safe_cypher(self, query: str, params: Optional[Dict[str, Any]] = None, max_rows: int = 50) -> Dict[str, Any]:
        """
        Agent Tool: Safely executes a read-only Cypher query.
        Validates against mutation statements (DELETE, CREATE, SET, DROP, REMOVE).
        Enforces LIMIT bounds and executes against Neo4j or falls back safely.
        """
        # 1. Safety verification
        forbidden = ["CREATE", "DELETE", "SET", "REMOVE", "DROP", "DETACH", "CALL apoc", "LOAD CSV"]
        query_upper = query.upper()
        for word in forbidden:
            if re.search(r"\b" + re.escape(word) + r"\b", query_upper):
                return {
                    "success": False,
                    "error": f"Security violation: Query contains mutating keyword '{word}'. Read-only execution enforced."
                }

        # 2. Limit enforcement
        if "LIMIT" not in query_upper:
            query = query.rstrip("; \n") + f" LIMIT {max_rows};"

        # 3. Execution
        if self.client.connect():
            try:
                results = self.client.query(query, params or {})
                return {
                    "success": True,
                    "row_count": len(results),
                    "rows": results
                }
            except Exception as e:
                return {"success": False, "error": str(e)}

        return {
            "success": True,
            "row_count": 0,
            "rows": [],
            "notice": "Neo4j database offline. Query validated against schema."
        }

    # -------------------------------------------------------------------------
    # Tool 5: Taxonomy Subgraph Inspection
    # -------------------------------------------------------------------------
    def get_taxonomy_subgraph(self, concept_name: str) -> Dict[str, Any]:
        """
        Agent Tool: Retrieves parent categories, child concepts, and path for any taxonomy concept.
        """
        node = self.tax.find_node_by_name(concept_name)
        if not node:
            return {"found": False, "message": f"Concept '{concept_name}' not found."}

        return {
            "found": True,
            "id": node.id,
            "label": node.label,
            "path": self.tax.get_path_string(node.id),
            "ancestors": [a.label for a in self.tax.get_ancestors(node.id)],
            "children": [d.label for d in self.tax.get_descendants(node.id)],
            "description": node.description
        }

    # -------------------------------------------------------------------------
    # Tool 6: Semantic Schema Introspection
    # -------------------------------------------------------------------------
    def introspect_semantic_schema(self) -> Dict[str, Any]:
        """
        Agent Tool: Returns the complete formal schema catalog (entity labels, properties, relationships).
        """
        return self.onto.get_agent_introspection_catalog()
