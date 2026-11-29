"""
Data models for Taxonomy.
Defines taxonomic nodes, hierarchical relationships (broader/narrower), and tree schemes.
"""

from typing import List, Optional, Dict, Any, Set
from pydantic import BaseModel, Field


class TaxonomyNode(BaseModel):
    id: str = Field(..., description="Deterministic URN or ID, e.g., 'tax:asset:data:rdbms_table'")
    name: str = Field(..., description="Machine-readable unique name in scope")
    label: str = Field(..., description="Human-readable concept title")
    parent_id: Optional[str] = Field(None, description="Parent node ID in the hierarchy (broader concept)")
    children_ids: List[str] = Field(default_factory=list, description="Child node IDs (narrower concepts)")
    description: Optional[str] = Field(None, description="Scope note / definition of this category")
    facets: Dict[str, Any] = Field(default_factory=dict, description="Categorical attributes (e.g., tier, domain)")
    metadata: Dict[str, Any] = Field(default_factory=dict)


class TaxonomyTree(BaseModel):
    id: str = Field(..., description="Identifier for this taxonomy hierarchy")
    name: str = Field(..., description="Name of the taxonomy, e.g., 'Enterprise Information Assets'")
    root_id: str = Field(..., description="ID of the root node")
    nodes: Dict[str, TaxonomyNode] = Field(default_factory=dict)

    def add_node(self, node: TaxonomyNode) -> None:
        self.nodes[node.id] = node
        if node.parent_id and node.parent_id in self.nodes:
            parent = self.nodes[node.parent_id]
            if node.id not in parent.children_ids:
                parent.children_ids.append(node.id)

        # Back-link any existing children that reference this node as parent
        for other in self.nodes.values():
            if other.parent_id == node.id and other.id not in node.children_ids:
                node.children_ids.append(other.id)
