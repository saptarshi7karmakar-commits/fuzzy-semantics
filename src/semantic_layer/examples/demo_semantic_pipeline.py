"""
Demonstration script for Deterministic Semantic & Knowledge Graph Pipeline.
Ingests SQL, JSON API, Markdown wiki, and technical manuals into a Neo4j Labeled Property Graph.
"""

import os
import sys
from pathlib import Path

# Add project root to sys.path
project_root = Path(__file__).resolve().parents[3]
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from src.semantic_layer.pipeline.orchestrator import SemanticKnowledgePipeline


def main():
    print("=" * 80)
    print("  DETERMINISTIC SEMANTIC & KNOWLEDGE GRAPH PIPELINE FOR AGENTIC WORKFLOWS")
    print("=" * 80)

    sample_dir = Path(__file__).resolve().parent / "sample_data"
    sql_path = sample_dir / "library_catalog.sql"
    json_path = sample_dir / "catalog_api.json"
    wiki_path = sample_dir / "architecture_wiki.md"
    manual_path = sample_dir / "standard_operating_procedure.txt"

    # Read inputs
    sql_content = sql_path.read_text(encoding="utf-8")
    json_content = json_path.read_text(encoding="utf-8")
    wiki_content = wiki_path.read_text(encoding="utf-8")
    manual_content = manual_path.read_text(encoding="utf-8")

    # Initialize Pipeline
    pipeline = SemanticKnowledgePipeline()

    print("\n[Stage 1] Ingesting multi-modal raw sources:")
    print(f"  - SQL Schema:            {sql_path.name}")
    print(f"  - Semi-structured API:   {json_path.name}")
    print(f"  - Internal Wiki:         {wiki_path.name}")
    print(f"  - Technical Manual:      {manual_path.name}")

    # Run deterministic pipeline
    report = pipeline.run_pipeline(
        sql_sources=[{"content": sql_content, "identifier": "library_catalog.sql", "db_name": "library_db"}],
        json_sources=[{"content": json_content, "identifier": "catalog_api.json", "service_name": "library_inventory_service"}],
        markdown_sources=[{"content": wiki_content, "identifier": "architecture_wiki.md", "title": "Library Architecture Wiki"}],
        manual_sources=[{"content": manual_content, "identifier": "standard_operating_procedure.txt", "title": "Inventory Reconciliation SOP"}],
        sync_to_neo4j=False  # Dry-run generates full Cypher script
    )

    print("\n[Stage 2] Pipeline Execution Summary:")
    summary = report.summary()
    for k, v in summary.items():
        print(f"  {k}: {v}")

    print("\n[Stage 3] Ontological Validation Status:")
    if report.validation_errors:
        print(f"  Found {len(report.validation_errors)} validation errors:")
        for err in report.validation_errors:
            print(f"    - {err}")
    else:
        print("  Ontology Compliance: 100% PASS (Zero validation errors)")

    print("\n[Stage 4] Neo4j Cypher DDL (Constraints & Indexes):")
    for stmt in report.ddl_statements[:4]:
        print(f"  {stmt}")
    if len(report.ddl_statements) > 4:
        print(f"  ... (+ {len(report.ddl_statements) - 4} more constraints/indexes)")

    print("\n[Stage 5] Neo4j MERGE Statements (Sample):")
    for stmt in report.cypher_statements[:6]:
        desc = f" [{stmt.description}]" if stmt.description else ""
        first_line = stmt.query.splitlines()[0]
        print(f"  - {first_line}{desc}")
    print(f"  ... Total Cypher Statements: {len(report.cypher_statements)}")

    # Save complete Cypher script to file
    output_cypher_file = sample_dir / "library_knowledge_graph.cypher"
    output_cypher_file.write_text(report.cypher_script, encoding="utf-8")
    print(f"\n[Artifact] Full runnable Cypher script exported to:\n  -> {output_cypher_file}")

    # Step 6: Agentic Tools Demonstration
    print("\n" + "=" * 80)
    print("  AGENTIC SEMANTIC TOOLS DEMONSTRATION")
    print("=" * 80)

    # 1. Term Resolution Tool
    print("\n1. Agent Tool: `resolve_vocabulary_term`")
    terms_to_test = ["varchar", "bigint", "sensitive", "production"]
    for t in terms_to_test:
        res = pipeline.agent_tools.resolve_vocabulary_term(t)
        if res["found"]:
            print(f"  '{t}' -> Canonical: '{res['canonical_name']}' | Domain: {res['domain']} | Label: '{res['preferred_label']}'")

    # 2. Taxonomy Traversal Tool
    print("\n2. Agent Tool: `get_taxonomy_classification`")
    tax_res = pipeline.agent_tools.get_taxonomy_classification("database_table")
    if tax_res["found"]:
        print(f"  Concept: {tax_res['label']}")
        print(f"  Hierarchical Path: {tax_res['hierarchical_path']}")
        print(f"  Sub-categories:    {tax_res['sub_categories']}")

    # 3. Ontology Entity Schema Introspection Tool
    print("\n3. Agent Tool: `get_ontology_entity_schema`")
    schema_res = pipeline.agent_tools.get_ontology_entity_schema("Table")
    if schema_res["found"]:
        print(f"  Label: {schema_res['label']} (PK: {schema_res['primary_key']})")
        print(f"  Properties: {list(schema_res['properties'].keys())}")
        print(f"  Allowed Outbound Relationships: {[r['relationship'] + ' -> ' + r['target_entity'] for r in schema_res['allowed_relationships']]}")

    # 4. Agent Cypher Template Generation
    print("\n4. Agent Tool: `generate_cypher_lookup`")
    cypher_query = pipeline.agent_tools.generate_cypher_lookup("Table", "name", "books")
    print("  Generated Query:\n" + "\n".join("    " + line for line in cypher_query.splitlines()))

    # 5. Agent System Prompt Context Injection
    print("\n5. Agent System Prompt Context (Excerpt):")
    context_prompt = pipeline.context_generator.generate_context_prompt()
    for line in context_prompt.splitlines()[:12]:
        print(f"  {line}")
    print("  ...")

    print("\n" + "=" * 80)
    print("  DEMO COMPLETE: KNOWLEDGE & SEMANTIC LAYER READY FOR AGENTIC WORKFLOWS")
    print("=" * 80)


if __name__ == "__main__":
    main()
