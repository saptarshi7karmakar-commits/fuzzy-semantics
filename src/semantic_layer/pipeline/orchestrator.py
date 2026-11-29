"""
End-to-End Deterministic Pipeline Orchestrator.
Coordinates Ingestion -> Vocabulary Normalization -> Taxonomy Classification ->
Ontology Validation -> Neo4j Cypher Generation & Persistence.
"""

from typing import List, Dict, Any, Optional
from ..controlled_vocab.registry import VocabularyRegistry
from ..controlled_vocab.default_vocabularies import get_default_vocabularies
from ..taxonomy.service import TaxonomyService
from ..taxonomy.default_taxonomies import get_default_taxonomies
from ..ontology.models import PropertyGraphSchema
from ..ontology.default_ontology import get_default_ontology
from ..ontology.validator import OntologyValidator, ValidationIssue
from ..ontology.schema_registry import OntologySchemaRegistry
from ..ingestion.base import IngestionResult, ParsedEntity, ParsedRelation
from ..ingestion.sql_parser import SQLSchemaParser
from ..ingestion.json_api_parser import JsonApiParser
from ..ingestion.markdown_wiki_parser import MarkdownWikiParser
from ..ingestion.doc_manual_parser import TechnicalManualParser
from ..graph.models import GraphNode, GraphEdge, CypherStatement
from ..graph.cypher_builder import CypherBuilder
from ..graph.neo4j_client import Neo4jGraphClient
from ..agentic.tools import AgentSemanticTools
from ..agentic.semantic_context import AgentSemanticContextGenerator
from ..agentic.retrieval_tools import DeterministicRetrievalToolSet
from ..agentic.mcp_server import SemanticGraphMcpServer


class SemanticPipelineReport:
    def __init__(self):
        self.ingestion_results: List[IngestionResult] = []
        self.validation_errors: List[ValidationIssue] = []
        self.nodes_generated: int = 0
        self.edges_generated: int = 0
        self.cypher_statements: List[CypherStatement] = []
        self.ddl_statements: List[str] = []
        self.cypher_script: str = ""

    def summary(self) -> Dict[str, Any]:
        return {
            "ingested_sources": len(self.ingestion_results),
            "nodes_generated": self.nodes_generated,
            "edges_generated": self.edges_generated,
            "validation_errors": len(self.validation_errors),
            "cypher_statements_count": len(self.cypher_statements),
            "status": "VALIDATED" if not self.validation_errors else "HAS_ISSUES"
        }


class SemanticKnowledgePipeline:
    """Deterministic orchestrator for building the knowledge and semantic layer."""

    def __init__(
        self,
        schema: Optional[PropertyGraphSchema] = None,
        vocab_registry: Optional[VocabularyRegistry] = None,
        taxonomy_service: Optional[TaxonomyService] = None,
        neo4j_client: Optional[Neo4jGraphClient] = None
    ):
        # 1. Vocabularies
        self.vocab = vocab_registry or VocabularyRegistry()
        if not vocab_registry:
            for v in get_default_vocabularies():
                self.vocab.register_vocabulary(v)

        # 2. Taxonomy
        self.taxonomy = taxonomy_service or TaxonomyService()
        if not taxonomy_service:
            for t in get_default_taxonomies():
                self.taxonomy.register_tree(t)

        # 3. Ontology
        self.schema = schema or get_default_ontology()
        self.ontology_registry = OntologySchemaRegistry(self.schema)
        self.validator = OntologyValidator(self.schema)

        # 4. Neo4j Client
        self.neo4j_client = neo4j_client or Neo4jGraphClient()

        # 5. Parsers
        self.sql_parser = SQLSchemaParser(self.vocab)
        self.json_parser = JsonApiParser(self.vocab)
        self.markdown_parser = MarkdownWikiParser(self.vocab)
        self.manual_parser = TechnicalManualParser(self.vocab)

        # 6. Agent Tools & Semantic Grounding
        self.agent_tools = AgentSemanticTools(self.vocab, self.taxonomy, self.ontology_registry)
        self.context_generator = AgentSemanticContextGenerator(self.vocab, self.taxonomy, self.ontology_registry)

        # 7. Deterministic Retrieval Toolset & MCP Server
        self.retrieval_toolset = DeterministicRetrievalToolSet(
            vocab_registry=self.vocab,
            taxonomy_service=self.taxonomy,
            ontology_registry=self.ontology_registry,
            neo4j_client=self.neo4j_client
        )
        self.mcp_server = SemanticGraphMcpServer(self.retrieval_toolset)

    def run_pipeline(
        self,
        sql_sources: Optional[List[Dict[str, str]]] = None,
        json_sources: Optional[List[Dict[str, str]]] = None,
        markdown_sources: Optional[List[Dict[str, str]]] = None,
        manual_sources: Optional[List[Dict[str, str]]] = None,
        sync_to_neo4j: bool = False
    ) -> SemanticPipelineReport:
        """
        Executes the full deterministic ingestion, validation, and LPG generation flow.
        """
        report = SemanticPipelineReport()

        # Generate DDL statements
        report.ddl_statements = self.ontology_registry.generate_cypher_constraints()

        # Step 1: Ingestion
        all_results: List[IngestionResult] = []

        if sql_sources:
            for src in sql_sources:
                res = self.sql_parser.parse(
                    content=src["content"],
                    source_identifier=src.get("identifier", "schema.sql"),
                    db_name=src.get("db_name", "main_db")
                )
                all_results.append(res)

        if json_sources:
            for src in json_sources:
                res = self.json_parser.parse(
                    content=src["content"],
                    source_identifier=src.get("identifier", "api_spec.json"),
                    service_name=src.get("service_name")
                )
                all_results.append(res)

        if markdown_sources:
            for src in markdown_sources:
                res = self.markdown_parser.parse(
                    content=src["content"],
                    source_identifier=src.get("identifier", "wiki.md"),
                    title=src.get("title")
                )
                all_results.append(res)

        if manual_sources:
            for src in manual_sources:
                res = self.manual_parser.parse(
                    content=src["content"],
                    source_identifier=src.get("identifier", "manual.txt"),
                    title=src.get("title")
                )
                all_results.append(res)

        report.ingestion_results = all_results

        # Step 2: Build LPG Graph Nodes and Edges
        graph_nodes: Dict[str, GraphNode] = {}
        graph_edges: List[GraphEdge] = []

        # 2a. Add Concept nodes for Taxonomy
        for tree_id, tree in self.taxonomy._trees.items():
            for t_node in tree.nodes.values():
                concept_node = GraphNode(
                    id=t_node.id,
                    labels={"Concept"},
                    properties={
                        "id": t_node.id,
                        "name": t_node.name,
                        "canonical_label": t_node.label,
                        "domain": "taxonomy",
                        "definition": t_node.description or ""
                    }
                )
                graph_nodes[concept_node.id] = concept_node
                if t_node.parent_id:
                    graph_edges.append(GraphEdge(
                        rel_type="NARROWER_THAN",
                        source_id=t_node.id,
                        source_label="Concept",
                        target_id=t_node.parent_id,
                        target_label="Concept"
                    ))

        # 2b. Add Concept nodes for Controlled Vocabularies
        for domain, vocab in self.vocab._vocabularies.items():
            for term in vocab.terms.values():
                term_node = GraphNode(
                    id=term.id,
                    labels={"Concept"},
                    properties={
                        "id": term.id,
                        "name": term.canonical_name,
                        "canonical_label": term.preferred_label,
                        "domain": term.domain,
                        "definition": term.definition or ""
                    }
                )
                graph_nodes[term_node.id] = term_node

        # 2c. Add Ingested Entities
        for res in all_results:
            for ent in res.entities:
                g_node = GraphNode(
                    id=ent.id,
                    labels={ent.label},
                    properties=ent.properties
                )
                graph_nodes[g_node.id] = g_node

                # Link to taxonomy concept if tagged
                if ent.taxonomy_concept_id:
                    graph_edges.append(GraphEdge(
                        rel_type="CLASSIFIED_AS",
                        source_id=ent.id,
                        source_label=ent.label,
                        target_id=ent.taxonomy_concept_id,
                        target_label="Concept"
                    ))

                # Link to vocabulary terms if tagged
                for term_id in ent.vocabulary_term_ids:
                    graph_edges.append(GraphEdge(
                        rel_type="CLASSIFIED_AS",
                        source_id=ent.id,
                        source_label=ent.label,
                        target_id=term_id,
                        target_label="Concept"
                    ))

            # Add Ingested Relations
            for rel in res.relations:
                graph_edges.append(GraphEdge(
                    rel_type=rel.rel_type,
                    source_id=rel.source_id,
                    source_label=rel.source_label,
                    target_id=rel.target_id,
                    target_label=rel.target_label,
                    properties=rel.properties
                ))

        # Step 3: Ontological Validation
        for node in graph_nodes.values():
            primary_label = sorted(list(node.labels))[0]
            issues = self.validator.validate_node(primary_label, node.id, node.properties)
            for iss in issues:
                if iss.severity == "ERROR":
                    report.validation_errors.append(iss)

        for edge in graph_edges:
            issues = self.validator.validate_edge(
                source_id=edge.source_id,
                source_label=edge.source_label,
                rel_type=edge.rel_type,
                target_id=edge.target_id,
                target_label=edge.target_label,
                properties=edge.properties
            )
            for iss in issues:
                if iss.severity == "ERROR":
                    report.validation_errors.append(iss)

        # Step 4: Cypher Generation
        nodes_list = list(graph_nodes.values())
        cypher_batch = CypherBuilder.build_batch(nodes_list, graph_edges)
        report.nodes_generated = len(nodes_list)
        report.edges_generated = len(graph_edges)
        report.cypher_statements = cypher_batch
        report.cypher_script = CypherBuilder.to_cypher_script(cypher_batch, report.ddl_statements)

        # Step 5: Populate retrieval toolset for deterministic retrieval & MCP
        self.retrieval_toolset.populate_in_memory_graph(graph_nodes, graph_edges)

        # Step 6: Optional live sync
        if sync_to_neo4j:
            self.neo4j_client.execute_statements(cypher_batch)

        return report
