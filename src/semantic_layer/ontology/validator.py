"""
Ontology Validator for Labeled Property Graph entities and relationships.
Guarantees determinism, strict type checking, and schema compliance prior to graph persistence.
"""

from typing import Dict, Any, List, Optional, Tuple
from .models import PropertyGraphSchema, DataType, EntityTypeDefinition, RelationTypeDefinition


class ValidationIssue:
    def __init__(self, severity: str, message: str, element_id: str, field: Optional[str] = None):
        self.severity = severity  # "ERROR" or "WARNING"
        self.message = message
        self.element_id = element_id
        self.field = field

    def __repr__(self) -> str:
        return f"[{self.severity}] ({self.element_id}{f'.{self.field}' if self.field else ''}): {self.message}"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "severity": self.severity,
            "element_id": self.element_id,
            "field": self.field,
            "message": self.message
        }


def check_data_type(value: Any, expected: DataType) -> bool:
    if value is None:
        return True
    if expected == DataType.STRING:
        return isinstance(value, str)
    if expected == DataType.INTEGER:
        return isinstance(value, int) and not isinstance(value, bool)
    if expected == DataType.DECIMAL:
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if expected == DataType.BOOLEAN:
        return isinstance(value, bool)
    if expected == DataType.TIMESTAMP:
        return isinstance(value, str)  # ISO8601 string checked elsewhere or generic string timestamp
    if expected == DataType.JSON:
        return isinstance(value, (dict, list, str))
    if expected == DataType.ARRAY:
        return isinstance(value, list)
    return True


class OntologyValidator:
    def __init__(self, schema: PropertyGraphSchema):
        self.schema = schema

    def validate_node(self, label: str, node_id: str, properties: Dict[str, Any]) -> List[ValidationIssue]:
        issues: List[ValidationIssue] = []
        entity_def: Optional[EntityTypeDefinition] = self.schema.entity_types.get(label)

        if not entity_def:
            issues.append(ValidationIssue(
                severity="ERROR",
                message=f"Undefined node label '{label}' in ontology.",
                element_id=node_id
            ))
            return issues

        # Check primary key
        pk = entity_def.primary_key
        if pk not in properties or properties[pk] is None or properties[pk] == "":
            issues.append(ValidationIssue(
                severity="ERROR",
                message=f"Missing primary key '{pk}' on node labeled '{label}'.",
                element_id=node_id,
                field=pk
            ))

        # Check defined properties
        for prop_name, prop_def in entity_def.properties.items():
            val = properties.get(prop_name)
            if prop_def.required and (val is None or val == ""):
                issues.append(ValidationIssue(
                    severity="ERROR",
                    message=f"Missing required property '{prop_name}'.",
                    element_id=node_id,
                    field=prop_name
                ))
            elif val is not None:
                if not check_data_type(val, prop_def.data_type):
                    issues.append(ValidationIssue(
                        severity="ERROR",
                        message=f"Value for '{prop_name}' ({type(val).__name__}) violates expected type {prop_def.data_type.value}.",
                        element_id=node_id,
                        field=prop_name
                    ))

        return issues

    def validate_edge(
        self,
        source_id: str,
        source_label: str,
        rel_type: str,
        target_id: str,
        target_label: str,
        properties: Optional[Dict[str, Any]] = None
    ) -> List[ValidationIssue]:
        issues: List[ValidationIssue] = []
        edge_id = f"({source_id})-[{rel_type}]->({target_id})"
        rel_def = self.schema.get_relation_definition(source_label, rel_type, target_label)

        if not rel_def:
            issues.append(ValidationIssue(
                severity="ERROR",
                message=f"Invalid relationship: ({source_label})-[{rel_type}]->({target_label}) not permitted by ontology.",
                element_id=edge_id
            ))
            return issues

        props = properties or {}
        for prop_name, prop_def in rel_def.properties.items():
            val = props.get(prop_name)
            if prop_def.required and (val is None or val == ""):
                issues.append(ValidationIssue(
                    severity="ERROR",
                    message=f"Missing required edge property '{prop_name}'.",
                    element_id=edge_id,
                    field=prop_name
                ))
            elif val is not None:
                if not check_data_type(val, prop_def.data_type):
                    issues.append(ValidationIssue(
                        severity="ERROR",
                        message=f"Value for '{prop_name}' ({type(val).__name__}) violates expected type {prop_def.data_type.value}.",
                        element_id=edge_id,
                        field=prop_name
                    ))

        return issues
