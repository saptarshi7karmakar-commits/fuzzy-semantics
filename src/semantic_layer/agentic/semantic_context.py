"""
Agent prompt context injection generator for grounding LLMs in the semantic layer.
"""

from typing import Optional
from ..controlled_vocab.registry import VocabularyRegistry
from ..taxonomy.service import TaxonomyService
from ..ontology.schema_registry import OntologySchemaRegistry


class AgentSemanticContextGenerator:
    """Generates structured semantic context to inject into LLM prompts."""

    def __init__(
        self,
        vocab_registry: VocabularyRegistry,
        taxonomy_service: TaxonomyService,
        ontology_registry: OntologySchemaRegistry
    ):
        self.vocab = vocab_registry
        self.tax = taxonomy_service
        self.onto = ontology_registry

    def generate_context_prompt(self) -> str:
        """Constructs markdown documentation of the semantic layer for LLM system prompt injection."""
        lines = [
            "### SEMANTIC & KNOWLEDGE GRAPH LAYER CONTEXT",
            "You are connected to an enterprise Knowledge Graph powered by Neo4j (Labeled Property Graph).",
            "Strict ontology, controlled vocabulary, and taxonomy rules apply.",
            "",
            "#### 1. Valid Entity Labels & Key Attributes:"
        ]

        for label, ent in sorted(self.onto.schema.entity_types.items()):
            props = ", ".join(sorted(ent.properties.keys()))
            lines.append(f"- **{label}** (PK: `{ent.primary_key}`): {ent.description} [Props: {props}]")

        lines.append("\n#### 2. Permitted Relationships:")
        for key, rel in sorted(self.onto.schema.relation_types.items()):
            lines.append(f"- `(:{rel.source_label})-[:{rel.rel_type}]->(:{rel.target_label})` ({rel.description})")

        lines.append("\n#### 3. Standard Vocabulary Domains:")
        for domain, vocab in sorted(self.vocab._vocabularies.items()):
            sample_terms = [t.canonical_name for t in sorted(vocab.terms.values(), key=lambda x: x.canonical_name)[:5]]
            lines.append(f"- **{domain}**: {vocab.description} (Examples: {', '.join(sample_terms)})")

        lines.append("\nAlways use `resolve_vocabulary_term` when processing user terms and `get_ontology_entity_schema` before writing Cypher queries.")
        return "\n".join(lines)
