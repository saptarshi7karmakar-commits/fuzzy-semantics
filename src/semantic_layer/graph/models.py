"""
Data models for Labeled Property Graph (Neo4j) nodes, edges, and Cypher statement batches.
"""

from typing import List, Dict, Any, Set
from pydantic import BaseModel, Field


class GraphNode(BaseModel):
    id: str = Field(..., description="Unique deterministic node primary key (URN or ID)")
    labels: Set[str] = Field(default_factory=set, description="Neo4j node labels (e.g. {'Table', 'Asset'})")
    properties: Dict[str, Any] = Field(default_factory=dict)

    def add_label(self, label: str) -> None:
        self.labels.add(label)


class GraphEdge(BaseModel):
    rel_type: str = Field(..., description="Neo4j Relationship Type (e.g. 'HAS_COLUMN')")
    source_id: str
    source_label: str
    target_id: str
    target_label: str
    properties: Dict[str, Any] = Field(default_factory=dict)


class CypherStatement(BaseModel):
    query: str
    params: Dict[str, Any] = Field(default_factory=dict)
    description: str = ""
