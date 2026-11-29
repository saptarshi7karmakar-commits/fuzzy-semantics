"""
LangGraph & LangChain Integration for Deterministic Agentic Knowledge Graph Retrieval.
Exposes tools decorated with `@tool` and provides a ready-to-run LangGraph ReAct agent.
"""

import json
from typing import List, Dict, Any, Optional

try:
    from langchain_core.tools import tool
    from langchain_core.messages import HumanMessage, SystemMessage
    from langgraph.prebuilt import create_react_agent
    from langchain_openai import ChatOpenAI
    LANGGRAPH_AVAILABLE = True
except ImportError:
    LANGGRAPH_AVAILABLE = False
    # Fallback dummy tool decorator for environments without langchain
    def tool(func):
        return func

from .retrieval_tools import DeterministicRetrievalToolSet


def build_langchain_tools(toolset: DeterministicRetrievalToolSet) -> List[Any]:
    """
    Creates a suite of LangChain/LangGraph compatible tools bound to the retrieval toolset.
    """

    @tool
    def search_semantic_entities(term: str, entity_label: Optional[str] = None) -> str:
        """Search the Knowledge Graph for entities matching a business or technical term or synonym.
        Optional entity_label filters by node label (e.g., 'Table', 'Service', 'ApiEndpoint', 'Document').
        """
        results = toolset.semantic_search_nodes(term=term, entity_label=entity_label)
        return json.dumps(results, indent=2)

    @tool
    def get_entity_neighborhood(node_id: str, direction: str = "BOTH") -> str:
        """Inspect the connected graph neighborhood for a given entity node ID (URN).
        direction can be 'BOTH', 'OUTGOING', or 'INCOMING'.
        Returns adjacent nodes and relationships (e.g. columns in a table, endpoints in a service).
        """
        res = toolset.get_entity_neighborhood(node_id=node_id, direction=direction)
        return json.dumps(res, indent=2)

    @tool
    def find_semantic_path(source_id: str, target_id: str) -> str:
        """Trace how two entities are connected in the Knowledge Graph across up to 3 relationship hops.
        Provide the source node ID (URN) and target node ID (URN).
        """
        paths = toolset.find_semantic_path(source_id=source_id, target_id=target_id)
        return json.dumps(paths, indent=2)

    @tool
    def get_entity_schema_definition(label: str) -> str:
        """Inspect the formal ontology schema for an entity type (e.g. 'Table', 'ApiEndpoint', 'Document').
        Lists allowed properties, required attributes, primary key, and allowed outbound relationships.
        """
        catalog = toolset.introspect_semantic_schema()
        entity_info = catalog["entities"].get(label)
        if entity_info:
            return json.dumps(entity_info, indent=2)
        return f"Label '{label}' not found in ontology. Available: {list(catalog['entities'].keys())}"

    @tool
    def query_graph_safely(cypher_query: str) -> str:
        """Execute a safe, read-only Cypher query against the knowledge graph.
        Mutations (CREATE, DELETE, SET, DROP) are strictly blocked.
        """
        res = toolset.execute_safe_cypher(cypher_query)
        return json.dumps(res, indent=2)

    return [
        search_semantic_entities,
        get_entity_neighborhood,
        find_semantic_path,
        get_entity_schema_definition,
        query_graph_safely,
    ]


RETRIEVAL_AGENT_PERSONA = (
    "You are an enterprise Knowledge Graph Agent specializing in deterministic data discovery.\\n"
    "Standard Operating Procedure:\\n"
    "1. When asked about a system, table, API, or policy, call `search_semantic_entities` first to locate canonical node IDs.\\n"
    "2. Inspect connections using `get_entity_neighborhood` to discover related schema, services, or documentation.\\n"
    "3. To trace linkages between two resources, invoke `find_semantic_path`.\\n"
    "4. Always verify schema properties via `get_entity_schema_definition` before drawing conclusions.\\n"
    "5. Provide structured, accurate answers citing exact entity IDs, relationships, and source documents."
)


def create_agentic_retrieval_graph(
    toolset: DeterministicRetrievalToolSet,
    model_name: str = "gpt-4o-mini",
    temperature: float = 0.0
):
    """
    Constructs a LangGraph ReAct agent equipped with the deterministic retrieval toolset.
    """
    if not LANGGRAPH_AVAILABLE:
        raise RuntimeError("langgraph and langchain-openai must be installed to create the agent workflow.")

    tools = build_langchain_tools(toolset)
    llm = ChatOpenAI(model=model_name, temperature=temperature)

    agent = create_react_agent(
        model=llm,
        tools=tools,
        state_modifier=RETRIEVAL_AGENT_PERSONA
    )
    return agent
