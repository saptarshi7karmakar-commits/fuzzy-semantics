"""
Data models for Controlled Vocabularies.
Provides canonical terms, preferred labels, synonyms, and validation statuses.
"""

from enum import Enum
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field


class TermStatus(str, Enum):
    ACTIVE = "ACTIVE"
    DEPRECATED = "DEPRECATED"
    PROVISIONAL = "PROVISIONAL"


class VocabularyTerm(BaseModel):
    id: str = Field(..., description="Unique deterministic identifier, e.g., 'vocab:data_type:integer'")
    canonical_name: str = Field(..., description="Machine-readable canonical token (snake_case or kebab-case)")
    preferred_label: str = Field(..., description="Human-readable standard label")
    synonyms: List[str] = Field(default_factory=list, description="Alternative tokens, legacy labels, aliases")
    domain: str = Field(..., description="Vocabulary domain/context, e.g., 'data_modeling', 'security'")
    definition: Optional[str] = Field(None, description="Clear semantic definition")
    status: TermStatus = Field(default=TermStatus.ACTIVE)
    metadata: Dict[str, Any] = Field(default_factory=dict)

    def matches(self, query: str) -> bool:
        """Deterministic exact or alias match (case-insensitive, whitespace trimmed)."""
        normalized_q = query.strip().lower()
        if self.canonical_name.lower() == normalized_q:
            return True
        if self.preferred_label.lower() == normalized_q:
            return True
        for syn in self.synonyms:
            if syn.strip().lower() == normalized_q:
                return True
        return False


class ControlledVocabulary(BaseModel):
    domain: str
    description: str
    version: str = "1.0.0"
    terms: Dict[str, VocabularyTerm] = Field(default_factory=dict)

    def add_term(self, term: VocabularyTerm) -> None:
        self.terms[term.id] = term
