"""
Deterministic Parser for Semi-Structured JSON, OpenAPI specifications, and API Logs.
Extracts Service and ApiEndpoint entities, HTTP operations, and data access links.
"""

import json
from typing import Dict, Any, Optional, List, Union
from .base import BaseParser, IngestionResult, ParsedEntity, ParsedRelation
from ..controlled_vocab.registry import VocabularyRegistry


class JsonApiParser(BaseParser):
    def __init__(self, vocab_registry: Optional[VocabularyRegistry] = None, default_service_name: str = "core_service"):
        self.vocab_registry = vocab_registry
        self.default_service_name = default_service_name

    def parse(self, content: str, source_identifier: str, **kwargs) -> IngestionResult:
        data = json.loads(content)
        result = IngestionResult(
            source_type="json_api",
            source_identifier=source_identifier,
            metadata={}
        )

        # Check if OpenAPI / Swagger format or API Log list
        if isinstance(data, dict) and ("openapi" in data or "swagger" in data or "paths" in data):
            self._parse_openapi(data, source_identifier, result, **kwargs)
        elif isinstance(data, list):
            self._parse_api_logs(data, source_identifier, result, **kwargs)
        elif isinstance(data, dict) and "logs" in data:
            self._parse_api_logs(data["logs"], source_identifier, result, **kwargs)
        else:
            self._parse_generic_service_json(data, source_identifier, result, **kwargs)

        return result

    def _parse_openapi(self, spec: Dict[str, Any], source_id: str, result: IngestionResult, **kwargs) -> None:
        info = spec.get("info", {})
        service_name = kwargs.get("service_name") or info.get("title", self.default_service_name).lower().replace(" ", "_")
        service_id = f"urn:service:{service_name}"

        result.add_entity(ParsedEntity(
            id=service_id,
            label="Service",
            properties={
                "id": service_id,
                "name": service_name,
                "version": info.get("version", "1.0.0"),
                "description": info.get("description", f"Service from {source_id}")
            },
            taxonomy_concept_id="tax:asset:interface:api"
        ))

        paths = spec.get("paths", {})
        for path, path_item in paths.items():
            if not isinstance(path_item, dict):
                continue
            for method, operation in path_item.items():
                if method.lower() not in ("get", "post", "put", "delete", "patch", "options", "head"):
                    continue
                method_upper = method.upper()
                endpoint_id = f"urn:service:{service_name}:endpoint:{method_upper}:{path.strip('/')}"
                summary = operation.get("summary") or operation.get("description") or f"{method_upper} {path}"

                # Infer primary status code
                responses = operation.get("responses", {})
                status_code = 200
                for code_str in ["200", "201", "204"]:
                    if code_str in responses:
                        status_code = int(code_str)
                        break

                result.add_entity(ParsedEntity(
                    id=endpoint_id,
                    label="ApiEndpoint",
                    properties={
                        "id": endpoint_id,
                        "path": path,
                        "method": method_upper,
                        "summary": summary,
                        "status_code": status_code
                    },
                    taxonomy_concept_id="tax:asset:interface:endpoint"
                ))

                result.add_relation(ParsedRelation(
                    rel_type="EXPOSES_ENDPOINT",
                    source_id=service_id,
                    source_label="Service",
                    target_id=endpoint_id,
                    target_label="ApiEndpoint"
                ))

                # Infer accessed table from path segment (e.g. /api/v1/users -> table 'users')
                segments = [s for s in path.strip("/").split("/") if not s.startswith("{") and s not in ("api", "v1", "v2")]
                if segments:
                    target_table_name = segments[-1].lower()
                    target_table_id = f"urn:db:main_db:table:{target_table_name}"
                    operation_type = "READ" if method_upper in ("GET", "HEAD") else "WRITE"
                    result.add_relation(ParsedRelation(
                        rel_type="ACCESSES_TABLE",
                        source_id=endpoint_id,
                        source_label="ApiEndpoint",
                        target_id=target_table_id,
                        target_label="Table",
                        properties={"operation": operation_type}
                    ))

    def _parse_api_logs(self, logs: List[Dict[str, Any]], source_id: str, result: IngestionResult, **kwargs) -> None:
        service_name = kwargs.get("service_name", self.default_service_name)
        service_id = f"urn:service:{service_name}"

        result.add_entity(ParsedEntity(
            id=service_id,
            label="Service",
            properties={
                "id": service_id,
                "name": service_name,
                "version": "runtime",
                "description": f"Service extracted from runtime API logs in {source_id}"
            },
            taxonomy_concept_id="tax:asset:interface:api"
        ))

        seen_endpoints = set()
        for log in logs:
            path = log.get("path") or log.get("endpoint") or log.get("url", "/unknown")
            method = (log.get("method") or "GET").upper()
            status_code = int(log.get("status") or log.get("status_code", 200))
            key = f"{method}:{path}"
            endpoint_id = f"urn:service:{service_name}:endpoint:{method}:{path.strip('/')}"

            if key not in seen_endpoints:
                seen_endpoints.add(key)
                result.add_entity(ParsedEntity(
                    id=endpoint_id,
                    label="ApiEndpoint",
                    properties={
                        "id": endpoint_id,
                        "path": path,
                        "method": method,
                        "summary": log.get("message") or f"Runtime telemetry for {method} {path}",
                        "status_code": status_code
                    },
                    taxonomy_concept_id="tax:asset:interface:endpoint"
                ))

                result.add_relation(ParsedRelation(
                    rel_type="EXPOSES_ENDPOINT",
                    source_id=service_id,
                    source_label="Service",
                    target_id=endpoint_id,
                    target_label="ApiEndpoint"
                ))

                # If log explicitly cites accessed table or resource
                target_table = log.get("target_table") or log.get("table")
                if target_table:
                    table_id = f"urn:db:main_db:table:{target_table.lower()}"
                    result.add_relation(ParsedRelation(
                        rel_type="ACCESSES_TABLE",
                        source_id=endpoint_id,
                        source_label="ApiEndpoint",
                        target_id=table_id,
                        target_label="Table",
                        properties={"operation": "READ" if method == "GET" else "WRITE"}
                    ))

    def _parse_generic_service_json(self, data: Dict[str, Any], source_id: str, result: IngestionResult, **kwargs) -> None:
        service_name = data.get("name", self.default_service_name)
        service_id = f"urn:service:{service_name}"
        result.add_entity(ParsedEntity(
            id=service_id,
            label="Service",
            properties={
                "id": service_id,
                "name": service_name,
                "version": data.get("version", "1.0.0"),
                "description": data.get("description", f"Generic service config {source_id}")
            },
            taxonomy_concept_id="tax:asset:interface:api"
        ))
