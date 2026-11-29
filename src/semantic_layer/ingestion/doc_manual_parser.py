"""
Deterministic Parser for Technical Manuals, SOPs, and Specifications (PDF/Text).
Extracts hierarchical chapters, system configurations, and semantic links.
"""

import re
from typing import Dict, Any, Optional, List
from .base import BaseParser, IngestionResult, ParsedEntity, ParsedRelation
from ..controlled_vocab.registry import VocabularyRegistry


class TechnicalManualParser(BaseParser):
    def __init__(self, vocab_registry: Optional[VocabularyRegistry] = None):
        self.vocab_registry = vocab_registry

    def parse(self, content: str, source_identifier: str, **kwargs) -> IngestionResult:
        result = IngestionResult(
            source_type="technical_manual",
            source_identifier=source_identifier,
            metadata={}
        )

        manual_title = kwargs.get("title")
        if not manual_title:
            first_line = content.strip().splitlines()[0] if content.strip() else "Technical Manual"
            manual_title = first_line.replace("#", "").strip() or "Standard Operating Manual"

        manual_id = f"urn:doc:manual:{source_identifier.split('/')[-1].replace('.', '_').lower()}"
        result.add_entity(ParsedEntity(
            id=manual_id,
            label="Document",
            properties={
                "id": manual_id,
                "title": manual_title,
                "doc_type": "technical_manual",
                "source_path": source_identifier,
                "version": kwargs.get("version", "1.0.0")
            },
            taxonomy_concept_id="tax:asset:knowledge:manual"
        ))

        # Detect chapter or section patterns, e.g.:
        # "1. Overview", "CHAPTER 2: Installation", "Section 3.1 Architecture"
        pattern = re.compile(
            r"^(?:(?:CHAPTER|SECTION)\s+([0-9\.]+)|([0-9]+\.[0-9]*))\s*[:\-\.]?\s*(.+)$",
            re.IGNORECASE | re.MULTILINE
        )

        matches = list(pattern.finditer(content))
        if not matches:
            # Fallback to double newline paragraphs or header-like lines
            lines = [line.strip() for line in content.splitlines() if line.strip()]
            sec_id = f"{manual_id}:sec:general"
            result.add_entity(ParsedEntity(
                id=sec_id,
                label="Section",
                properties={
                    "id": sec_id,
                    "title": "General Instructions",
                    "level": 1,
                    "content": "\n".join(lines[:20])
                },
                taxonomy_concept_id="tax:asset:knowledge:section"
            ))
            result.add_relation(ParsedRelation(
                rel_type="HAS_SECTION",
                source_id=manual_id,
                source_label="Document",
                target_id=sec_id,
                target_label="Section"
            ))
            return result

        for i, match in enumerate(matches):
            sec_num = match.group(1) or match.group(2) or str(i + 1)
            sec_title = match.group(3).strip()
            sec_id = f"{manual_id}:sec:{sec_num.replace('.', '_')}"

            # Calculate content between current header and next header
            start_pos = match.end()
            end_pos = matches[i + 1].start() if i + 1 < len(matches) else len(content)
            sec_body = content[start_pos:end_pos].strip()

            level = sec_num.count(".") + 1 if "." in sec_num else 1

            result.add_entity(ParsedEntity(
                id=sec_id,
                label="Section",
                properties={
                    "id": sec_id,
                    "title": f"{sec_num} {sec_title}",
                    "level": level,
                    "content": sec_body[:500]
                },
                taxonomy_concept_id="tax:asset:knowledge:section"
            ))

            result.add_relation(ParsedRelation(
                rel_type="HAS_SECTION",
                source_id=manual_id,
                source_label="Document",
                target_id=sec_id,
                target_label="Section"
            ))

            # Detect referenced services or tables mentioned in this section
            for table_ref in set(re.findall(r"(?:table)\s+[`']?([a-zA-Z0-9_]+)[`']?", sec_body, re.IGNORECASE)):
                if table_ref.lower() not in ("of", "the", "and", "in"):
                    result.add_relation(ParsedRelation(
                        rel_type="DOCUMENTS_ENTITY",
                        source_id=sec_id,
                        source_label="Section",
                        target_id=f"urn:db:main_db:table:{table_ref.lower()}",
                        target_label="Table"
                    ))

            for service_ref in set(re.findall(r"(?:service)\s+[`']?([a-zA-Z0-9_]+)[`']?", sec_body, re.IGNORECASE)):
                if service_ref.lower() not in ("of", "the", "and", "in"):
                    result.add_relation(ParsedRelation(
                        rel_type="DOCUMENTS_ENTITY",
                        source_id=sec_id,
                        source_label="Section",
                        target_id=f"urn:service:{service_ref.lower()}",
                        target_label="Service"
                    ))

        return result
