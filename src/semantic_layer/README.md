# Deterministic Semantic & Knowledge Graph Pipeline for Agentic Workflows

A deterministic, production-grade pipeline that transforms heterogeneous data assets (SQL DDL schemas, semi-structured JSON / API logs, Markdown wikis, and technical manuals/PDFs) into an enterprise **Labeled Property Graph (Neo4j, Cypher)** backed by **Controlled Vocabularies**, a **Taxonomy**, and a formal **Property Graph Ontology**.

Features a production-ready **Agentic Retrieval Toolset** compatible with **LangGraph**, **LangChain**, and the **Model Context Protocol (MCP)** for bounded, hallucination-free Cypher traversal.

---

## 📑 Table of Contents
1. [Why Deterministic Semantic Layers for AI Agents?](#-why-deterministic-semantic-layers-for-ai-agents)
2. [End-to-End System Architecture](#-end-to-end-system-architecture)
3. [Critical Components Deep Dive](#-critical-components-deep-dive)
   - [1. Controlled Vocabularies Layer](#1-controlled-vocabularies-layer-controlled_vocab)
   - [2. Taxonomy Hierarchy Layer](#2-taxonomy-hierarchy-layer-taxonomy)
   - [3. Property Graph Ontology & Validation Layer](#3-property-graph-ontology--validation-layer-ontology)
   - [4. Multi-Modal Ingestion Engines](#4-multi-modal-ingestion-engines-ingestion)
   - [5. Cypher Query Builder & Neo4j Client](#5-cypher-query-builder--neo4j-client-graph)
   - [6. Agentic Semantic Interface & Tooling](#6-agentic-semantic-interface--tooling-agentic)
   - [7. Pipeline Orchestrator](#7-pipeline-orchestrator-pipeline)
4. [Agentic Retrieval Toolset (MCP & LangGraph)](#-agentic-retrieval-toolset-mcp--langgraph)
   - [Deterministic Retrieval Toolset Primitives](#deterministic-retrieval-toolset-primitives)
   - [Model Context Protocol (MCP) Server](#model-context-protocol-mcp-server)
   - [LangGraph Agent Workflow](#langgraph-agent-workflow)
5. [Data Flow & Lifecycle Trace](#-data-flow--lifecycle-trace)
6. [Directory & Module Layout](#-directory--module-layout)
7. [Quickstart & Demo Walkthrough](#-quickstart--demo-walkthrough)
8. [Integrating with Agent Workflows (LangGraph / LangChain)](#-integrating-with-agent-workflows-langgraph--langchain)

---

## 🎯 Why Deterministic Semantic Layers for AI Agents?

Autonomous agents (ReAct loops, LangGraph state machines, multi-agent networks) struggle when interacting with raw enterprise data lakes or unstructured text:
- **Hallucinated Cypher/SQL Queries**: Agents guess table names, column labels, and edge types that do not exist.
- **Synonym Confusion**: Inconsistent terminology across teams (e.g. `varchar` vs `text` vs `string`, `prod` vs `live`, `client` vs `patron`).
- **Unbounded Graph Traversal**: Querying graphs without schema constraints creates explosive Cartesian joins and slow query plans.
- **Data Drift**: Ingestion without strict ontology validation corrupts graph integrity over time.

This pipeline eliminates non-determinism by enforcing strict, deterministic tiers:
1. **Normalization**: Every token is canonicalized against controlled vocabularies.
2. **Classification**: Every asset is placed in an acyclic taxonomic hierarchy.
3. **Ontological Conformance**: Every entity and relationship is validated against typed LPG models before writing.
4. **Idempotent Ingestion**: Every graph write is an idempotent `MERGE` query.
5. **Agent Grounding**: Agents are equipped with introspection tools and prompt context injection so they only write valid, constrained queries.

---

## 🏛️ End-to-End System Architecture

```mermaid
flowchart TD
    subgraph S1["1. Multi-Modal Ingestion Engines"]
        SQL["SQL Schemas & DDL\n(Tables, PKs, FKs, Types)"] --> SQLP["SQLSchemaParser"]
        API["APIs & Logs\n(OpenAPI 3.0, JSON, Telemetry)"] --> JSONP["JsonApiParser"]
        WIKI["Wikis & Markdown\n(Headings, Entity Mentions)"] --> WIKIP["MarkdownWikiParser"]
        DOC["Manuals & SOPs\n(Chapters, Specs, Guidelines)"] --> DOCP["TechnicalManualParser"]
    end

    subgraph S2["2. Semantic Foundation Tier"]
        CV["Controlled Vocabularies\n• Canonical tokens & synonyms\n• Inverted normalized lookup index\n• Domains: types, statuses, security"]
        TAX["Taxonomy Hierarchy\n• Multi-tier Concept trees (IS-A)\n• Acyclic verification\n• Path & ancestor/descendant resolution"]
        ONT["Property Graph Ontology\n• Node Labels & Properties\n• Edge Types & Cardinalities\n• Strict Type Validator\n• Cypher DDL (Constraints/Indexes)"]
    end

    SQLP & JSONP & WIKIP & DOCP --> CV
    CV --> TAX
    TAX --> ONT

    subgraph S3["3. Graph Transformation & Persistence"]
        ONT --> OV["OntologyValidator\n(100% schema enforcement)"]
        OV --> CB["CypherBuilder\n(Idempotent MERGE generator)"]
        CB --> N4J["Neo4jGraphClient\n• Offline Dry-Run (.cypher export)\n• Live Driver Transaction Execution"]
    end

    subgraph S4["4. Agentic Retrieval & Tooling (MCP / LangGraph)"]
        N4J & ONT & TAX & CV --> RT["DeterministicRetrievalToolSet\n• semantic_search_nodes\n• get_entity_neighborhood\n• find_semantic_path\n• execute_safe_cypher\n• get_taxonomy_subgraph"]
        RT --> MCP["Model Context Protocol (MCP) Server\n• JSON-RPC 2.0 (tools/list, tools/call)"]
        RT --> LG["LangGraph ReAct Agent Workflow\n• LangChain @tool wrappers\n• Strict Persona & Loop Guardrails"]
    end
```

---

## 🔬 Critical Components Deep Dive

### 1. Controlled Vocabularies Layer (`controlled_vocab/`)
- **Purpose**: Establishes machine-readable, canonical terminology across disparate data sources.
- **Key Modules**:
  - [`models.py`](file:///Users/sapp/PycharmProjects/PythonProject/src/semantic_layer/controlled_vocab/models.py): `VocabularyTerm` defines canonical tokens, preferred human labels, aliases/synonyms, scope definitions, and lifecycle statuses (`ACTIVE`, `DEPRECATED`, `PROVISIONAL`).
  - [`registry.py`](file:///Users/sapp/PycharmProjects/PythonProject/src/semantic_layer/controlled_vocab/registry.py): `VocabularyRegistry` implements deterministic token normalization (collapsing whitespace, snake_casing, punctuation stripping) and builds dual inverted indices:
    1. Domain-scoped index `(domain, normalized_token) -> VocabularyTerm`
    2. Global fallback index `normalized_token -> List[VocabularyTerm]` (sorted deterministically by term ID).
  - [`default_vocabularies.py`](file:///Users/sapp/PycharmProjects/PythonProject/src/semantic_layer/controlled_vocab/default_vocabularies.py): Seed vocabularies for:
    - `data_type`: canonicalizes `varchar`, `text`, `nvarchar` → `string`; `bigint`, `int4`, `smallint` → `integer`.
    - `lifecycle_status`: canonicalizes `prod`, `live`, `running` → `active`; `sunset`, `legacy` → `deprecated`.
    - `security_classification`: canonicalizes `gdpr`, `sensitive`, `restricted` → `pii`.

### 2. Taxonomy Hierarchy Layer (`taxonomy/`)
- **Purpose**: Classifies all ingested assets into formal broader/narrower (IS-A) concept schemes.
- **Key Modules**:
  - [`models.py`](file:///Users/sapp/PycharmProjects/PythonProject/src/semantic_layer/taxonomy/models.py): `TaxonomyNode` captures hierarchical concepts, parent/child pointers, facet metadata, and tree schemes.
  - [`service.py`](file:///Users/sapp/PycharmProjects/PythonProject/src/semantic_layer/taxonomy/service.py): `TaxonomyService` provides:
    - Path serialization (e.g. `Information Asset > Structured Data > Relational Database`).
    - Ancestor and descendant resolution using deterministic breadth-first graph traversal.
    - Graph cycle prevention via `validate_acyclic()`.
  - [`default_taxonomies.py`](file:///Users/sapp/PycharmProjects/PythonProject/src/semantic_layer/taxonomy/default_taxonomies.py): Enterprise Asset taxonomy structuring `Structured Data` (Database, Table, Column), `Interfaces & Services` (REST API, Endpoint), and `Knowledge Documents` (Wikis, Manuals, Sections).

### 3. Property Graph Ontology & Validation Layer (`ontology/`)
- **Purpose**: Governs the Labeled Property Graph (LPG) schema. Guarantees that only valid nodes, properties, and relationships enter Neo4j.
- **Key Modules**:
  - [`models.py`](file:///Users/sapp/PycharmProjects/PythonProject/src/semantic_layer/ontology/models.py): Formal metamodel for LPG:
    - `EntityTypeDefinition`: Neo4j node labels, primary key property name, required/optional properties, data types (`DataType`), and unique/indexed flags.
    - `RelationTypeDefinition`: Edge types, domain (source label), range (target label), `Cardinality` (`1:1`, `1:N`, `N:1`, `N:M`), and edge attributes.
  - [`validator.py`](file:///Users/sapp/PycharmProjects/PythonProject/src/semantic_layer/ontology/validator.py): `OntologyValidator` performs pre-write validation:
    - Validates node primary key presence and non-emptiness.
    - Validates data type compliance (string, integer, decimal, boolean, timestamp, json, array).
    - Enforces permitted relationship topologies (rejects invalid edges like `Column -[CONTAINS_TABLE]-> Database`).
  - [`schema_registry.py`](file:///Users/sapp/PycharmProjects/PythonProject/src/semantic_layer/ontology/schema_registry.py): Generates Neo4j 5.x Cypher DDL statements for uniqueness constraints and indexes.
  - [`default_ontology.py`](file:///Users/sapp/PycharmProjects/PythonProject/src/semantic_layer/ontology/default_ontology.py): Enterprise ontology defining entities (`Database`, `Table`, `Column`, `Service`, `ApiEndpoint`, `Document`, `Section`, `Concept`) and relations (`CONTAINS_TABLE`, `HAS_COLUMN`, `REFERENCES_COLUMN`, `EXPOSES_ENDPOINT`, `ACCESSES_TABLE`, `HAS_SECTION`, `SUBSECTION_OF`, `DOCUMENTS_ENTITY`, `CLASSIFIED_AS`, `NARROWER_THAN`).

### 4. Multi-Modal Ingestion Engines (`ingestion/`)
- **Purpose**: Deterministically extracts semantic entities and relationships from the 4 primary formats without relying on stochastic LLM parsing.
- **Key Modules**:
  - [`sql_parser.py`](file:///Users/sapp/PycharmProjects/PythonProject/src/semantic_layer/ingestion/sql_parser.py): Parses SQL DDL, extracts `Database`, `Table`, and `Column` entities, inline and explicit `PRIMARY KEY` and `FOREIGN KEY` constraints (`REFERENCES_COLUMN`), and maps data types through the controlled vocabulary.
  - [`json_api_parser.py`](file:///Users/sapp/PycharmProjects/PythonProject/src/semantic_layer/ingestion/json_api_parser.py): Ingests OpenAPI 3.0 / Swagger specs and JSON API telemetry logs. Extracts `Service` and `ApiEndpoint` entities, linking them to underlying tables via `ACCESSES_TABLE`.
  - [`markdown_wiki_parser.py`](file:///Users/sapp/PycharmProjects/PythonProject/src/semantic_layer/ingestion/markdown_wiki_parser.py): Parses markdown documents into heading trees (`HAS_SECTION`, `SUBSECTION_OF`), extracting semantic mentions of tables and services (`DOCUMENTS_ENTITY`).
  - [`doc_manual_parser.py`](file:///Users/sapp/PycharmProjects/PythonProject/src/semantic_layer/ingestion/doc_manual_parser.py): Ingests technical manuals and SOPs, segmenting chapters/sections and linking operational instructions to physical tables and services.

### 5. Cypher Query Builder & Neo4j Client (`graph/`)
- **Purpose**: Translates validated entities into idempotent, executable Neo4j Cypher statements.
- **Key Modules**:
  - [`cypher_builder.py`](file:///Users/sapp/PycharmProjects/PythonProject/src/semantic_layer/graph/cypher_builder.py): Generates idempotent `MERGE` statements:
    ```cypher
    MERGE (n:Table {id: $id})
    ON CREATE SET n += $props
    ON MATCH SET n += $props;
    ```
    And relationship merges:
    ```cypher
    MATCH (s:Database {id: $source_id})
    MATCH (t:Table {id: $target_id})
    MERGE (s)-[r:CONTAINS_TABLE]->(t)
    ON CREATE SET r += $props
    ON MATCH SET r += $props;
    ```
  - [`neo4j_client.py`](file:///Users/sapp/PycharmProjects/PythonProject/src/semantic_layer/graph/neo4j_client.py): **`Neo4jGraphClient`**
    - **Dual-Mode Execution**:
      - **Live Execution**: When Neo4j credentials and driver are available, connects via Bolt protocol and executes transactions in managed sessions.
      - **Offline Dry-Run**: If Neo4j is offline or in CI/CD sandbox environments, gracefully executes in dry-run mode, formatting complete, runnable `.cypher` scripts without failing.
    - **Connection Resiliency**: Verifies connectivity with automatic fallback and reports detailed batch metrics (`executed_count`, `errors`).
    - **Read Queries**: Offers parameterized Cypher read helper `query()` for agent lookup tools.

### 6. Agentic Semantic Interface & Tooling (`agentic/`)
- **Purpose**: Provides autonomous agents with deterministic tools to navigate the knowledge graph and introspect schemas.
- **Key Modules**:
  - [`tools.py`](file:///Users/sapp/PycharmProjects/PythonProject/src/semantic_layer/agentic/tools.py): Basic semantic helpers for term resolution, taxonomy path, and entity schemas.
  - [`semantic_context.py`](file:///Users/sapp/PycharmProjects/PythonProject/src/semantic_layer/agentic/semantic_context.py): Generates structured markdown prompt context for agent grounding.
  - [`retrieval_tools.py`](file:///Users/sapp/PycharmProjects/PythonProject/src/semantic_layer/agentic/retrieval_tools.py): Complete deterministic retrieval toolset (see next section).
  - [`mcp_server.py`](file:///Users/sapp/PycharmProjects/PythonProject/src/semantic_layer/agentic/mcp_server.py): Standard JSON-RPC 2.0 Model Context Protocol server.
  - [`langgraph_agent.py`](file:///Users/sapp/PycharmProjects/PythonProject/src/semantic_layer/agentic/langgraph_agent.py): LangGraph / LangChain tool decorators and ReAct workflow constructor.

### 7. Pipeline Orchestrator (`pipeline/`)
- **Purpose**: Coordinates the end-to-end workflow: Ingestion → Normalization → Classification → Validation → Cypher Generation → Storage Sync → Toolset Population.
- **Key Module**:
  - [`orchestrator.py`](file:///Users/sapp/PycharmProjects/PythonProject/src/semantic_layer/pipeline/orchestrator.py): `SemanticKnowledgePipeline` coordinates parser dispatch, concept graph creation, ontology validation, Cypher compilation, and directly populates `retrieval_toolset` and `mcp_server`.

---

## ⚡ Agentic Retrieval Toolset (MCP & LangGraph)

The agentic retrieval toolset provides safe, bounded, ontology-governed graph traversal primitives designed specifically to eliminate agent hallucinations.

### Deterministic Retrieval Toolset Primitives ([`retrieval_tools.py`](file:///Users/sapp/PycharmProjects/PythonProject/src/semantic_layer/agentic/retrieval_tools.py))

| Tool Primitive | Arguments | Description & Guardrail |
| :--- | :--- | :--- |
| `semantic_search_nodes` | `term: str, entity_label: Optional[str], limit: int` | Searches entities matching a business/technical term or synonym. Automatically resolves synonyms through the Controlled Vocabulary before querying. |
| `get_entity_neighborhood` | `node_id: str, direction: str, allowed_relations: Optional[List[str]], limit: int` | Performs **bounded 1-hop traversal**. Traverses inbound/outbound relationships and returns adjacent entities without Cartesian explosion. |
| `find_semantic_path` | `source_id: str, target_id: str, max_hops: int` | Discovers deterministic semantic paths connecting two entities across up to 3 hops (e.g., tracing `Service -> ApiEndpoint -> Table`). |
| `execute_safe_cypher` | `query: str, params: Optional[Dict], max_rows: int` | **Strict Read-Only Execution**: RegEx-validates queries against mutating keywords (`CREATE`, `DELETE`, `SET`, `DROP`, `REMOVE`, `DETACH`) and enforces strict `LIMIT` bounds. |
| `get_taxonomy_subgraph` | `concept_name: str` | Retrieves taxonomic classification paths, ancestors, and child concepts for a given concept. |
| `introspect_semantic_schema` | *(none)* | Returns the full formal schema catalog (entity types, allowed properties, data types, primary keys, and relationships). |

### Model Context Protocol (MCP) Server ([`mcp_server.py`](file:///Users/sapp/PycharmProjects/PythonProject/src/semantic_layer/agentic/mcp_server.py))

The `SemanticGraphMcpServer` provides standard **JSON-RPC 2.0** tool serving compatible with MCP clients (Claude Desktop, cursor, custom agent harnesses):

- **Supported Methods**:
  - `initialize`: Protocol version handshake (`2024-11-05`) and tool capabilities.
  - `tools/list`: Emits strict JSON schemas for all 6 deterministic retrieval tools.
  - `tools/call`: Dispatches tool invocations and formats structured text results.
  - `run_stdio_server()`: Runs over `sys.stdin`/`sys.stdout` for IPC with external agent processes.

### LangGraph Agent Workflow ([`langgraph_agent.py`](file:///Users/sapp/PycharmProjects/PythonProject/src/semantic_layer/agentic/langgraph_agent.py))

Exposes the toolset as `@tool`-decorated functions for LangChain and LangGraph:
- `search_semantic_entities`
- `get_entity_neighborhood`
- `find_semantic_path`
- `get_entity_schema_definition`
- `query_graph_safely`

Provides `create_agentic_retrieval_graph(toolset, model_name, temperature)` which constructs an autonomous ReAct agent bound to `RETRIEVAL_AGENT_PERSONA` with strict operating procedures:
1. Always resolve entities via `search_semantic_entities` first.
2. Inspect connections using `get_entity_neighborhood`.
3. Verify properties via `get_entity_schema_definition`.
4. Provide structured, accurate answers citing exact entity URNs and source files.

---

## 🔄 Data Flow & Lifecycle Trace

Trace of how a column definition moves through the deterministic pipeline:

```
1. SQL Input:
   "publication_year INT" in CREATE TABLE books

2. Ingestion (SQLSchemaParser):
   - Extracts raw type: "int"
   - Generates URN: "urn:db:library_db:table:books:col:publication_year"

3. Controlled Vocabulary Normalization (VocabularyRegistry):
   - Looks up "int" in domain "data_type" -> Resolves to "integer"
   - Tags entity with vocabulary concept: "vocab:data_type:integer"

4. Taxonomy Classification (TaxonomyService):
   - Tags column entity with concept "tax:asset:structured:column"

5. Ontological Validation (OntologyValidator):
   - Validates node label "Column" against ontology definition
   - Validates required fields: "id" (present), "name" (present), "data_type" (present)
   - Checks edge: (Table)-[:HAS_COLUMN]->(Column) -> VALID

6. Graph Transformation (CypherBuilder):
   - Emits Cypher node: MERGE (n:Column {id: 'urn:db:library_db:table:books:col:publication_year'}) ...
   - Emits Cypher edge: MATCH (s:Table ...), (t:Column ...) MERGE (s)-[:HAS_COLUMN]->(t) ...

7. Neo4j Sync (Neo4jGraphClient):
   - Persists node and edge to Neo4j database or exports to .cypher script.

8. Agent Tool Access (Agentic Retrieval Toolset / MCP / LangGraph):
   - Agent calls search_semantic_entities("books") -> Discovers Table node.
   - Agent calls get_entity_neighborhood("urn:db:library_db:table:books") -> Inspects columns and APIs.
   - Agent executes validated read-only Cypher query without hallucination.
```

---

## 📁 Directory & Module Layout

```
src/semantic_layer/
├── __init__.py
├── controlled_vocab/          # Controlled Vocabularies & Normalization
│   ├── __init__.py
│   ├── models.py              # VocabularyTerm, ControlledVocabulary, TermStatus
│   ├── registry.py            # Inverted index lookup & token canonicalization
│   └── default_vocabularies.py # Pre-seeded vocabularies (data_type, lifecycle, security)
├── taxonomy/                  # Taxonomy Hierarchy & Traversal
│   ├── __init__.py
│   ├── models.py              # TaxonomyNode, TaxonomyTree
│   ├── service.py             # BFS traversal, path resolution, acyclic checks
│   └── default_taxonomies.py  # Enterprise Information Assets hierarchy
├── ontology/                  # Property Graph Ontology (LPG)
│   ├── __init__.py
│   ├── models.py              # EntityTypeDefinition, RelationTypeDefinition, DataType, Cardinality
│   ├── validator.py           # Strict schema validation engine
│   ├── schema_registry.py     # Neo4j Cypher DDL (Constraints & Indexes) generator
│   └── default_ontology.py    # Default schema (Database, Table, Column, Service, Endpoint, etc.)
├── ingestion/                 # Multi-Modal Ingestion Engines
│   ├── __init__.py
│   ├── base.py                # BaseParser, IngestionResult, ParsedEntity, ParsedRelation
│   ├── sql_parser.py          # SQL DDL schema parser
│   ├── json_api_parser.py     # OpenAPI specs & JSON API logs parser
│   ├── markdown_wiki_parser.py# Markdown/Wiki hierarchy & entity references parser
│   └── doc_manual_parser.py   # Technical manuals & SOPs parser
├── graph/                     # Neo4j Labeled Property Graph Layer
│   ├── __init__.py
│   ├── models.py              # GraphNode, GraphEdge, CypherStatement
│   ├── cypher_builder.py      # Idempotent MERGE Cypher generator & script exporter
│   └── neo4j_client.py        # Neo4j client with offline dry-run & live execution modes
├── agentic/                   # Semantic Layer Tools for AI Agents (MCP & LangGraph)
│   ├── __init__.py
│   ├── tools.py               # Basic deterministic tools (term resolution, schema introspection)
│   ├── semantic_context.py    # System prompt context injection generator
│   ├── retrieval_tools.py     # DeterministicRetrievalToolSet (Search, Neighborhood, Path, Safe Cypher)
│   ├── mcp_server.py          # Model Context Protocol (MCP) JSON-RPC 2.0 Server
│   └── langgraph_agent.py     # LangGraph ReAct Agent & LangChain @tool wrappers
├── pipeline/                  # End-to-End Orchestrator
│   ├── __init__.py
│   └── orchestrator.py        # SemanticKnowledgePipeline orchestrator
└── examples/
    ├── sample_data/           # Multi-modal input fixtures (SQL, JSON, MD, TXT)
    │   ├── library_catalog.sql
    │   ├── catalog_api.json
    │   ├── architecture_wiki.md
    │   └── standard_operating_procedure.txt
    ├── demo_semantic_pipeline.py # End-to-end pipeline execution demonstration
    └── demo_agentic_retrieval.py # Agentic Retrieval (MCP & LangGraph) demonstration
```

---

## 🚀 Quickstart & Demo Walkthrough

### 1. Run the End-to-End Pipeline Demonstration
Ingests all 4 multi-modal files, validates them against the ontology, and builds the Neo4j Cypher script:
```bash
python3 src/semantic_layer/examples/demo_semantic_pipeline.py
```

### 2. Run the Agentic Retrieval (MCP & LangGraph) Demonstration
Executes deterministic Cypher graph traversal, 1-hop neighborhood inspection, multi-hop semantic path finding, safe Cypher execution, and MCP JSON-RPC tool calls:
```bash
python3 src/semantic_layer/examples/demo_agentic_retrieval.py
```

Sample output:
```text
================================================================================
  AGENTIC RETRIEVAL (MCP / LANGGRAPH) TOOLSET FOR DETERMINISTIC CYPHER TRAVERSAL
================================================================================

[Setup] Knowledge Graph populated: 48 nodes, 62 edges.

--------------------------------------------------------------------------------
PART 1: DETERMINISTIC GRAPH TRAVERSAL PRIMITIVES
--------------------------------------------------------------------------------
1.1 `semantic_search_nodes` (Term: 'books', Label: 'Table')
  -> Found Node: urn:db:library_db:table:books (Labels: ['Table'])
     Properties: {'id': 'urn:db:library_db:table:books', 'name': 'books', ...}

1.2 `get_entity_neighborhood` (Node: 'urn:db:library_db:table:books')
  Outbound relationships (3):
    -[:HAS_COLUMN]-> (Column: urn:db:library_db:table:books:col:id)
    -[:HAS_COLUMN]-> (Column: urn:db:library_db:table:books:col:title)
  Inbound relationships (4):
    <-[:ACCESSES_TABLE]- (ApiEndpoint: urn:service:library_inventory_service:endpoint:GET:api/v1/books)
    <-[:DOCUMENTS_ENTITY]- (Document: urn:doc:wiki:architecture_wiki)

1.3 `find_semantic_path` (From Service To Table)
  Path 1 (2 hops): (library_inventory_service)-[:EXPOSES_ENDPOINT]->(api/v1/books)-[:ACCESSES_TABLE]->(books)

1.4 `execute_safe_cypher` Safety Enforcement
  Read Query Success: True
  Mutating Query Blocked: True
  Security Error: Security violation: Query contains mutating keyword 'DELETE'.

--------------------------------------------------------------------------------
PART 2: MODEL CONTEXT PROTOCOL (MCP) INTERFACE
--------------------------------------------------------------------------------
2.1 MCP `initialize` Response:
  Server: {'name': 'semantic-knowledge-graph-mcp', 'version': '1.0.0'}
2.2 MCP `tools/list` Registered Tools (6):
  ['semantic_search_nodes', 'get_entity_neighborhood', 'find_semantic_path', ...]
2.3 MCP `tools/call` for `get_entity_neighborhood`:
  Target Node: urn:service:library_inventory_service
  Exposed Endpoints Count: 3
```

### 3. Run the Unit Test Suites
```bash
python3 -m unittest tests/test_semantic_pipeline.py
python3 -m unittest tests/test_agentic_retrieval.py
```

---

## 🤖 Integrating with Agent Workflows (LangGraph / LangChain)

### Using with LangGraph
```python
from src.semantic_layer.pipeline.orchestrator import SemanticKnowledgePipeline
from src.semantic_layer.agentic.langgraph_agent import create_agentic_retrieval_graph, build_langchain_tools

# 1. Run pipeline to populate knowledge graph
pipeline = SemanticKnowledgePipeline()
pipeline.run_pipeline(sql_sources=[...], json_sources=[...])

# 2. Extract LangChain tools
tools = build_langchain_tools(pipeline.retrieval_toolset)

# 3. Create ready-to-run LangGraph agent
agent = create_agentic_retrieval_graph(pipeline.retrieval_toolset, model_name="gpt-4o-mini")

# 4. Invoke agent
response = agent.invoke({
    "messages": [("user", "Which API endpoints interact with the 'books' table, and what document specifies it?")]
})
```

### Running as an MCP Server (Model Context Protocol)
Integrate the knowledge graph with Claude Desktop or cursor:
```python
from src.semantic_layer.pipeline.orchestrator import SemanticKnowledgePipeline

pipeline = SemanticKnowledgePipeline()
pipeline.run_pipeline(...)

# Start stdio MCP server for agent hosts
pipeline.mcp_server.run_stdio_server()
```
