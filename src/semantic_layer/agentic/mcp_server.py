"""
Model Context Protocol (MCP) Server for Deterministic Knowledge Graph Retrieval.
Implements JSON-RPC 2.0 protocol for tool discovery (tools/list) and tool calling (tools/call).
Can run over stdio or be integrated as an in-process MCP server for agent hosts.
"""

import sys
import json
from typing import Dict, Any, List, Optional
from .retrieval_tools import DeterministicRetrievalToolSet


class SemanticGraphMcpServer:
    """MCP Server exposing deterministic Cypher & semantic graph retrieval tools."""

    def __init__(self, toolset: DeterministicRetrievalToolSet):
        self.toolset = toolset
        self.tool_definitions = self._register_tool_schemas()

    def _register_tool_schemas(self) -> List[Dict[str, Any]]:
        return [
            {
                "name": "semantic_search_nodes",
                "description": "Searches for nodes in the Knowledge Graph matching a business or technical term or synonym. Automatically resolves synonyms through the Controlled Vocabulary.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "term": {
                            "type": "string",
                            "description": "Business or technical token (e.g. 'books', 'loans', 'varchar', 'patron')"
                        },
                        "entity_label": {
                            "type": "string",
                            "description": "Optional node label filter (e.g. 'Table', 'Column', 'Service', 'ApiEndpoint', 'Document')"
                        },
                        "limit": {
                            "type": "integer",
                            "description": "Maximum number of nodes to return (default 10)",
                            "default": 10
                        }
                    },
                    "required": ["term"]
                }
            },
            {
                "name": "get_entity_neighborhood",
                "description": "Performs bounded 1-hop traversal from an entity node ID. Retrieves inbound and outbound connected relationships and adjacent entities without Cartesian explosion.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "node_id": {
                            "type": "string",
                            "description": "The exact node primary key or URN (e.g. 'urn:db:library_db:table:books')"
                        },
                        "direction": {
                            "type": "string",
                            "enum": ["BOTH", "OUTGOING", "INCOMING"],
                            "description": "Traversal direction",
                            "default": "BOTH"
                        },
                        "allowed_relations": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "Optional list of permitted relationship types (e.g. ['HAS_COLUMN', 'ACCESSES_TABLE'])"
                        },
                        "limit": {
                            "type": "integer",
                            "description": "Maximum relations to return per direction (default 25)",
                            "default": 25
                        }
                    },
                    "required": ["node_id"]
                }
            },
            {
                "name": "find_semantic_path",
                "description": "Discovers deterministic semantic paths connecting two entities across up to 3 hops in the Knowledge Graph.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "source_id": {
                            "type": "string",
                            "description": "Source entity URN (e.g. 'urn:service:library_inventory_service')"
                        },
                        "target_id": {
                            "type": "string",
                            "description": "Target entity URN (e.g. 'urn:db:library_db:table:books')"
                        },
                        "max_hops": {
                            "type": "integer",
                            "description": "Maximum graph traversal hops (default 3)",
                            "default": 3
                        }
                    },
                    "required": ["source_id", "target_id"]
                }
            },
            {
                "name": "execute_safe_cypher",
                "description": "Executes a strictly read-only, validated Cypher query. Mutating queries (CREATE, DELETE, SET, DROP) are rejected with security errors.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "query": {
                            "type": "string",
                            "description": "Read-only Cypher query (e.g. 'MATCH (t:Table)-[:HAS_COLUMN]->(c:Column) RETURN t.name, c.name')"
                        },
                        "params": {
                            "type": "object",
                            "description": "Cypher query parameters dictionary"
                        },
                        "max_rows": {
                            "type": "integer",
                            "description": "Maximum rows returned (enforces LIMIT bound)",
                            "default": 50
                        }
                    },
                    "required": ["query"]
                }
            },
            {
                "name": "get_taxonomy_subgraph",
                "description": "Retrieves the taxonomic hierarchical classification tree (ancestors, children, path string) for a concept.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "concept_name": {
                            "type": "string",
                            "description": "Name or token of concept (e.g. 'database_table', 'rest_api')"
                        }
                    },
                    "required": ["concept_name"]
                }
            },
            {
                "name": "introspect_semantic_schema",
                "description": "Returns the complete formal ontology schema catalog of all entity types, allowed properties, data types, and valid relationships.",
                "inputSchema": {
                    "type": "object",
                    "properties": {}
                }
            }
        ]

    def handle_request(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """
        Dispatches standard JSON-RPC 2.0 MCP requests:
        - initialize
        - tools/list
        - tools/call
        """
        method = request.get("method")
        req_id = request.get("id")

        if method == "initialize":
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "protocolVersion": "2024-11-05",
                    "serverInfo": {
                        "name": "semantic-knowledge-graph-mcp",
                        "version": "1.0.0"
                    },
                    "capabilities": {
                        "tools": {}
                    }
                }
            }

        elif method == "tools/list":
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "tools": self.tool_definitions
                }
            }

        elif method == "tools/call":
            params = request.get("params", {})
            name = params.get("name")
            args = params.get("arguments", {})
            return self._dispatch_tool_call(req_id, name, args)

        else:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {
                    "code": -32601,
                    "message": f"Method '{method}' not found."
                }
            }

    def _dispatch_tool_call(self, req_id: Any, tool_name: str, args: Dict[str, Any]) -> Dict[str, Any]:
        try:
            if tool_name == "semantic_search_nodes":
                res = self.toolset.semantic_search_nodes(
                    term=args.get("term", ""),
                    entity_label=args.get("entity_label"),
                    limit=args.get("limit", 10)
                )
            elif tool_name == "get_entity_neighborhood":
                res = self.toolset.get_entity_neighborhood(
                    node_id=args.get("node_id", ""),
                    direction=args.get("direction", "BOTH"),
                    allowed_relations=args.get("allowed_relations"),
                    limit=args.get("limit", 25)
                )
            elif tool_name == "find_semantic_path":
                res = self.toolset.find_semantic_path(
                    source_id=args.get("source_id", ""),
                    target_id=args.get("target_id", ""),
                    max_hops=args.get("max_hops", 3)
                )
            elif tool_name == "execute_safe_cypher":
                res = self.toolset.execute_safe_cypher(
                    query=args.get("query", ""),
                    params=args.get("params"),
                    max_rows=args.get("max_rows", 50)
                )
            elif tool_name == "get_taxonomy_subgraph":
                res = self.toolset.get_taxonomy_subgraph(
                    concept_name=args.get("concept_name", "")
                )
            elif tool_name == "introspect_semantic_schema":
                res = self.toolset.introspect_semantic_schema()
            else:
                return {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "error": {"code": -32602, "message": f"Unknown tool: '{tool_name}'"}
                }

            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [
                        {
                            "type": "text",
                            "text": json.dumps(res, indent=2)
                        }
                    ]
                }
            }
        except Exception as e:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "isError": True,
                    "content": [{"type": "text", "text": f"Tool execution failed: {str(e)}"}]
                }
            }

    def run_stdio_server(self) -> None:
        """Runs the MCP server over standard input/output (stdio JSON-RPC line delimited)."""
        for line in sys.stdin:
            line_str = line.strip()
            if not line_str:
                continue
            try:
                req = json.loads(line_str)
                resp = self.handle_request(req)
                sys.stdout.write(json.dumps(resp) + "\n")
                sys.stdout.flush()
            except Exception as e:
                err_resp = {
                    "jsonrpc": "2.0",
                    "id": None,
                    "error": {"code": -32700, "message": f"Parse error: {str(e)}"}
                }
                sys.stdout.write(json.dumps(err_resp) + "\n")
                sys.stdout.flush()
