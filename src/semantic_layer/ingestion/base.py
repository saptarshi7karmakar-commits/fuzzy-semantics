"""
Base models and abstract class for deterministic ingestion parsers.
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field


class ParsedEntity(BaseModel):
    id: str = Field(..., description="Deterministic URN or ID")
    label: str = Field(..., description="Ontology Entity Label (e.g. Table, Column, Service)")
    properties: Dict[str, Any] = Field(default_factory=dict)
    taxonomy_concept_id: Optional[str] = None
    vocabulary_term_ids: List[str] = Field(default_factory=list)


class ParsedRelation(BaseModel):
    rel_type: str = Field(..., description="Ontology Relation Type (e.g. HAS_COLUMN)")
    source_id: str
    source_label: str
    target_id: str
    target_label: str
    properties: Dict[str, Any] = Field(default_factory=dict)


class IngestionResult(BaseModel):
    source_type: str
    source_identifier: str
    entities: List[ParsedEntity] = Field(default_factory=list)
    relations: List[ParsedRelation] = Field(default_factory=list)
    metadata: Dict[str, Any] = Field(default_factory=dict)

    def add_entity(self, entity: ParsedEntity) -> None:
        self.entities.append(entity)

    def add_relation(self, relation: ParsedRelation) -> None:
        self.relations.append(relation)


class BaseParser(ABC):
    @abstractmethod
    def parse(self, content: str, source_identifier: str, **kwargs) -> IngestionResult:
        """Parses the raw content deterministically into structured entities and relations."""
        pass
