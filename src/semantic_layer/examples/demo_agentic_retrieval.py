"""
Demonstration of Agentic Retrieval Toolset with MCP (Model Context Protocol) and LangGraph.
Showcases deterministic Cypher graph traversal, neighborhood inspection, path finding,
and agentic workflows on the ingested knowledge graph.
"""

import sys
import json
from pathlib import Path

# Add project root to sys.path
project_root = Path(__file__).resolve().parents[3]
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from src.semantic_layer.pipeline.orchestrator import SemanticKnowledgePipeline
from src.semantic_layer.agentic.langgraph_agent import (
    build_langchain_tools,
    LANGGRAPH_AVAILABLE,
    create_agentic_retrieval_graph
)


def main():
    print("=" * 80)
    print("  AGENTIC RETRIEVAL (MCP / LANGGRAPH) TOOLSET FOR DETERMINISTIC CYPHER TRAVERSAL")
    print("=" * 80)

    # 1. Run Pipeline to ingest knowledge graph
    sample_dir = Path(__file__).resolve().parent / "sample_data"
    sql_content = (sample_dir / "library_catalog.sql").read_text(encoding="utf-8")
    json_content = (sample_dir / "catalog_api.json").read_text(encoding="utf-8")
    wiki_content = (sample_dir / "architecture_wiki.md").read_text(encoding="utf-8")
    manual_content = (sample_dir / "standard_operating_procedure.txt").read_text(encoding="utf-8")

    pipeline = SemanticKnowledgePipeline()
    report = pipeline.run_pipeline(
        sql_sources=[{"content": sql_content, "identifier": "library_catalog.sql", "db_name": "library_db"}],
        json_sources=[{"content": json_content, "identifier": "catalog_api.json", "service_name": "library_inventory_service"}],
        markdown_sources=[{"content": wiki_content, "identifier": "architecture_wiki.md", "title": "Library Architecture Wiki"}],
        manual_sources=[{"content": manual_content, "identifier": "standard_operating_procedure.txt", "title": "Inventory SOP"}],
        sync_to_neo4j=False
    )
    print(f"\n[Setup] Knowledge Graph populated: {report.nodes_generated} nodes, {report.edges_generated} edges.\n")

    toolset = pipeline.retrieval_toolset
    mcp_server = pipeline.mcp_server

    # -------------------------------------------------------------------------
    # Part 1: Deterministic Retrieval Toolset Direct Executions
    # -------------------------------------------------------------------------
    print("-" * 80)
    print("PART 1: DETERMINISTIC GRAPH TRAVERSAL PRIMITIVES")
    print("-" * 80)

    # 1.1 Semantic Search with Synonym Canonicalization
    print("\n1.1 `semantic_search_nodes` (Term: 'books', Label: 'Table')")
    nodes = toolset.semantic_search_nodes("books", entity_label="Table")
    for n in nodes:
        print(f"  -> Found Node: {n['id']} (Labels: {n['labels']})")
        print(f"     Properties: {n['properties']}")

    # 1.2 Bounded Entity Neighborhood Traversal (1-Hop)
    books_urn = "urn:db:library_db:table:books"
    print(f"\n1.2 `get_entity_neighborhood` (Node: '{books_urn}')")
    neighborhood = toolset.get_entity_neighborhood(books_urn, direction="BOTH", limit=10)
    print(f"  Labels: {neighborhood['labels']}")
    print(f"  Outbound relationships ({neighborhood['outbound_count']}):")
    for out_rel in neighborhood["outbound"][:5]:
        print(f"    -[:{out_rel['rel_type']}]-> ({out_rel['target_label']}: {out_rel['target_id']})")
    print(f"  Inbound relationships ({neighborhood['inbound_count']}):")
    for in_rel in neighborhood["inbound"][:5]:
        print(f"    <-[:{in_rel['rel_type']}]- ({in_rel['source_label']}: {in_rel['source_id']})")

    # 1.3 Semantic Path Finding (Connecting Service to Table across API Endpoints)
    service_urn = "urn:service:library_inventory_service"
    print(f"\n1.3 `find_semantic_path` (From '{service_urn}' To '{books_urn}')")
    paths = toolset.find_semantic_path(service_urn, books_urn, max_hops=3)
    if paths:
        for idx, p in enumerate(paths, 1):
            hops_str = " -> ".join(
                f"({e['source'].split(':')[-1]})-[:{e['rel_type']}]->({e['target'].split(':')[-1]})"
                for e in p["edge_sequence"]
            )
            print(f"  Path {idx} ({p['hops']} hops): {hops_str}")
    else:
        print("  No paths found within hop limit.")

    # 1.4 Safe Cypher Execution & Mutation Blocking
    print("\n1.4 `execute_safe_cypher` Safety Enforcement")
    safe_query = "MATCH (t:Table) RETURN t.name, t.schema_name LIMIT 5;"
    safe_res = toolset.execute_safe_cypher(safe_query)
    print(f"  Read Query Success: {safe_res['success']}")

    unsafe_query = "MATCH (n:Table) DETACH DELETE n;"
    blocked_res = toolset.execute_safe_cypher(unsafe_query)
    print(f"  Mutating Query Blocked: {not blocked_res['success']}")
    print(f"  Security Error: {blocked_res.get('error')}")

    # -------------------------------------------------------------------------
    # Part 2: Model Context Protocol (MCP) Server Interface
    # -------------------------------------------------------------------------
    print("\n" + "-" * 80)
    print("PART 2: MODEL CONTEXT PROTOCOL (MCP) INTERFACE")
    print("-" * 80)

    # 2.1 MCP Initialize
    init_request = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {}
    }
    init_response = mcp_server.handle_request(init_request)
    print(f"\n2.1 MCP `initialize` Response:\n  Server: {init_response['result']['serverInfo']}")

    # 2.2 MCP Tools List
    list_request = {
        "jsonrpc": "2.0",
        "id": 2,
        "method": "tools/list",
        "params": {}
    }
    list_response = mcp_server.handle_request(list_request)
    registered_tools = [t["name"] for t in list_response["result"]["tools"]]
    print(f"\n2.2 MCP `tools/list` Registered Tools ({len(registered_tools)}):\n  {registered_tools}")

    # 2.3 MCP Tool Call (Dispatch get_entity_neighborhood via MCP protocol)
    call_request = {
        "jsonrpc": "2.0",
        "id": 3,
        "method": "tools/call",
        "params": {
            "name": "get_entity_neighborhood",
            "arguments": {
                "node_id": "urn:service:library_inventory_service",
                "direction": "OUTGOING"
            }
        }
    }
    call_response = mcp_server.handle_request(call_request)
    call_text = json.loads(call_response["result"]["content"][0]["text"])
    print(f"\n2.3 MCP `tools/call` for `get_entity_neighborhood`:")
    print(f"  Target Node: {call_text['node_id']}")
    print(f"  Exposed Endpoints Count: {call_text['outbound_count']}")
    for edge in call_text["outbound"][:3]:
        print(f"    -> {edge['rel_type']}: {edge['target_id']}")

    # -------------------------------------------------------------------------
    # Part 3: LangGraph / LangChain Agent Tool Integration
    # -------------------------------------------------------------------------
    print("\n" + "-" * 80)
    print("PART 3: LANGGRAPH & LANGCHAIN INTEGRATION")
    print("-" * 80)

    lc_tools = build_langchain_tools(toolset)
    print(f"\nBuilt {len(lc_tools)} LangChain tools:")
    for t in lc_tools:
        name = getattr(t, "name", t.__name__)
        doc = getattr(t, "description", t.__doc__).splitlines()[0] if getattr(t, "description", t.__doc__) else ""
        print(f"  - `{name}`: {doc}")

    # Simulate an Agent Tool Invocation
    print("\nSimulating Agent execution of `search_semantic_entities` tool for 'loans':")
    search_tool = next(t for t in lc_tools if getattr(t, "name", t.__name__) == "search_semantic_entities")
    if hasattr(search_tool, "invoke"):
        tool_output = search_tool.invoke({"term": "loans", "entity_label": "Table"})
    else:
        tool_output = search_tool(term="loans", entity_label="Table")
    parsed_output = json.loads(tool_output)
    for hit in parsed_output:
        print(f"  Agent Retrieved: {hit['id']} (Name: {hit['properties'].get('name')})")

    print("\n" + "=" * 80)
    print("  AGENTIC RETRIEVAL DEMONSTRATION COMPLETE")
    print("=" * 80)


if __name__ == "__main__":
    main()
