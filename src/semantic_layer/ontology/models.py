"""
Ontology models tailored for Labeled Property Graphs (Neo4j).
Defines Entity Types (Node Labels), Relationship Types (Edge Types),
properties, data types, constraints, and cardinalities.
"""

from enum import Enum
from typing import List, Dict, Any, Optional, Set
from pydantic import BaseModel, Field


class DataType(str, Enum):
    STRING = "string"
    INTEGER = "integer"
    DECIMAL = "decimal"
    BOOLEAN = "boolean"
    TIMESTAMP = "timestamp"
    JSON = "json"
    ARRAY = "array"


class Cardinality(str, Enum):
    ONE_TO_ONE = "1:1"
    ONE_TO_MANY = "1:N"
    MANY_TO_ONE = "N:1"
    MANY_TO_MANY = "N:M"


class PropertyDefinition(BaseModel):
    name: str = Field(..., description="Property key, e.g. 'title', 'urn', 'created_at'")
    data_type: DataType = Field(default=DataType.STRING)
    required: bool = Field(default=False)
    unique: bool = Field(default=False, description="Whether this property requires a unique constraint")
    indexed: bool = Field(default=False, description="Whether an index should be created for this property")
    description: Optional[str] = None
    default_value: Optional[Any] = None


class EntityTypeDefinition(BaseModel):
    label: str = Field(..., description="Neo4j Node Label, e.g. 'Table', 'ApiEndpoint', 'Document'")
    description: str
    properties: Dict[str, PropertyDefinition] = Field(default_factory=dict)
    primary_key: str = Field(default="id", description="Primary key property name")
    taxonomy_node_id: Optional[str] = Field(None, description="Linked Taxonomy concept ID")
    parent_label: Optional[str] = Field(None, description="Optional parent label for inheritance")

    def get_property(self, prop_name: str) -> Optional[PropertyDefinition]:
        return self.properties.get(prop_name)


class RelationTypeDefinition(BaseModel):
    rel_type: str = Field(..., description="Neo4j Relationship Type (e.g. 'HAS_COLUMN', 'EXPOSES_ENDPOINT')")
    source_label: str = Field(..., description="Source node label (Domain)")
    target_label: str = Field(..., description="Target node label (Range)")
    cardinality: Cardinality = Field(default=Cardinality.ONE_TO_MANY)
    description: str
    properties: Dict[str, PropertyDefinition] = Field(default_factory=dict)
    symmetric: bool = False
    inverse_name: Optional[str] = None


class PropertyGraphSchema(BaseModel):
    version: str = "1.0.0"
    name: str = "Enterprise Property Graph Ontology"
    entity_types: Dict[str, EntityTypeDefinition] = Field(default_factory=dict)
    relation_types: Dict[str, RelationTypeDefinition] = Field(default_factory=dict)

    def add_entity_type(self, entity_type: EntityTypeDefinition) -> None:
        self.entity_types[entity_type.label] = entity_type

    def add_relation_type(self, relation_type: RelationTypeDefinition) -> None:
        key = f"{relation_type.source_label}-{relation_type.rel_type}->{relation_type.target_label}"
        self.relation_types[key] = relation_type

    def get_relation_definition(self, source_label: str, rel_type: str, target_label: str) -> Optional[RelationTypeDefinition]:
        key = f"{source_label}-{rel_type}->{target_label}"
        return self.relation_types.get(key)
