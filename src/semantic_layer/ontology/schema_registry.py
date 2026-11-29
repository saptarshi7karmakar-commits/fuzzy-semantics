"""
Schema Registry for managing and serializing Property Graph Ontologies.
Generates deterministic Neo4j Cypher DDL (Constraints, Indexes) and agent introspection catalogs.
"""

from typing import List, Dict, Any, Optional
from .models import PropertyGraphSchema, EntityTypeDefinition, RelationTypeDefinition, DataType


class OntologySchemaRegistry:
    def __init__(self, schema: Optional[PropertyGraphSchema] = None):
        self.schema = schema or PropertyGraphSchema()

    def set_schema(self, schema: PropertyGraphSchema) -> None:
        self.schema = schema

    def generate_cypher_constraints(self) -> List[str]:
        """
        Generates deterministic Neo4j 5.x Cypher DDL statements for uniqueness constraints and indexes.
        """
        statements: List[str] = []

        # Sort keys deterministically
        for label in sorted(self.schema.entity_types.keys()):
            entity_def = self.schema.entity_types[label]
            pk = entity_def.primary_key

            # Unique constraint on primary key
            constraint_name = f"constraint_{label.lower()}_{pk}"
            statements.append(
                f"CREATE CONSTRAINT {constraint_name} IF NOT EXISTS "
                f"FOR (n:{label}) REQUIRE n.{pk} IS UNIQUE;"
            )

            # Additional unique constraints and indexes
            for prop_name, prop_def in sorted(entity_def.properties.items()):
                if prop_name == pk:
                    continue
                if prop_def.unique:
                    c_name = f"constraint_{label.lower()}_{prop_name}"
                    statements.append(
                        f"CREATE CONSTRAINT {c_name} IF NOT EXISTS "
                        f"FOR (n:{label}) REQUIRE n.{prop_name} IS UNIQUE;"
                    )
                elif prop_def.indexed:
                    idx_name = f"index_{label.lower()}_{prop_name}"
                    statements.append(
                        f"CREATE INDEX {idx_name} IF NOT EXISTS "
                        f"FOR (n:{label}) ON (n.{prop_name});"
                    )

        return statements

    def get_agent_introspection_catalog(self) -> Dict[str, Any]:
        """
        Provides structured metadata summary for AI agent context injection and tool calling.
        """
        catalog = {
            "name": self.schema.name,
            "version": self.schema.version,
            "entities": {},
            "relations": []
        }

        for label, entity_def in sorted(self.schema.entity_types.items()):
            catalog["entities"][label] = {
                "description": entity_def.description,
                "primary_key": entity_def.primary_key,
                "properties": {
                    p_name: {
                        "type": p_def.data_type.value,
                        "required": p_def.required,
                        "description": p_def.description
                    }
                    for p_name, p_def in sorted(entity_def.properties.items())
                }
            }

        for key, rel_def in sorted(self.schema.relation_types.items()):
            catalog["relations"].append({
                "source": rel_def.source_label,
                "relationship": rel_def.rel_type,
                "target": rel_def.target_label,
                "cardinality": rel_def.cardinality.value,
                "description": rel_def.description
            })

        return catalog
