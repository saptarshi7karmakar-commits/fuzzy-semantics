"""
Semantic tools tailored for Agentic Workflows (e.g. LangGraph, LangChain, ReAct agents).
Provides deterministic term resolution, taxonomy lookups, schema introspection,
and graph traversal query templates.
"""

from typing import Dict, Any, List, Optional
from ..controlled_vocab.registry import VocabularyRegistry
from ..taxonomy.service import TaxonomyService
from ..ontology.schema_registry import OntologySchemaRegistry


class AgentSemanticTools:
    """Suite of deterministic semantic tools exposed to autonomous agents."""

    def __init__(
        self,
        vocab_registry: VocabularyRegistry,
        taxonomy_service: TaxonomyService,
        ontology_registry: OntologySchemaRegistry
    ):
        self.vocab = vocab_registry
        self.tax = taxonomy_service
        self.onto = ontology_registry

    def resolve_vocabulary_term(self, term: str, domain: Optional[str] = None) -> Dict[str, Any]:
        """
        Agent tool: Resolves an ambiguous business or technical term, synonym,
        or abbreviation to its canonical standard term.
        """
        match = self.vocab.resolve(term, domain=domain)
        if match:
            return {
                "found": True,
                "canonical_name": match.canonical_name,
                "preferred_label": match.preferred_label,
                "domain": match.domain,
                "definition": match.definition,
                "status": match.status.value,
                "id": match.id
            }
        return {
            "found": False,
            "query": term,
            "message": f"Term '{term}' not found in controlled vocabulary."
        }

    def get_taxonomy_classification(self, concept_name: str) -> Dict[str, Any]:
        """
        Agent tool: Retrieves the taxonomic hierarchical path, broader categories,
        and narrower child concepts for a given concept.
        """
        node = self.tax.find_node_by_name(concept_name)
        if not node:
            return {
                "found": False,
                "query": concept_name,
                "message": f"Concept '{concept_name}' not found in taxonomy."
            }

        path = self.tax.get_path_string(node.id)
        ancestors = [a.label for a in self.tax.get_ancestors(node.id)]
        descendants = [d.label for d in self.tax.get_descendants(node.id)]

        return {
            "found": True,
            "node_id": node.id,
            "label": node.label,
            "hierarchical_path": path,
            "parent_categories": ancestors,
            "sub_categories": descendants,
            "description": node.description
        }

    def get_ontology_entity_schema(self, label: str) -> Dict[str, Any]:
        """
        Agent tool: Retrieves the formal property graph schema for an entity type
        (allowed properties, data types, primary key, and outbound relationships).
        """
        entity_def = self.onto.schema.entity_types.get(label)
        if not entity_def:
            available = sorted(list(self.onto.schema.entity_types.keys()))
            return {
                "found": False,
                "requested_label": label,
                "available_labels": available,
                "message": f"Entity '{label}' does not exist in ontology."
            }

        outbound_rels = []
        for key, rel in self.onto.schema.relation_types.items():
            if rel.source_label == label:
                outbound_rels.append({
                    "relationship": rel.rel_type,
                    "target_entity": rel.target_label,
                    "cardinality": rel.cardinality.value,
                    "description": rel.description
                })

        return {
            "found": True,
            "label": entity_def.label,
            "description": entity_def.description,
            "primary_key": entity_def.primary_key,
            "properties": {
                p_name: {
                    "type": p_def.data_type.value,
                    "required": p_def.required,
                    "description": p_def.description
                }
                for p_name, p_def in sorted(entity_def.properties.items())
            },
            "allowed_relationships": outbound_rels
        }

    def generate_cypher_lookup(self, entity_label: str, property_name: str, property_value: Any) -> str:
        """
        Agent tool: Produces a validated Cypher query template to inspect a node and its 1-hop neighborhood.
        """
        return (
            f"MATCH (n:{entity_label} {{{property_name}: '{property_value}'}})\n"
            f"OPTIONAL MATCH (n)-[r]->(target)\n"
            f"RETURN n, type(r) AS rel, labels(target) AS target_labels, target.id AS target_id, target.name AS target_name\n"
            f"LIMIT 50;"
        )
