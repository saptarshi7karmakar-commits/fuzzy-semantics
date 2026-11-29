"""
Deterministic Parser for Internal Wikis, Markdown, and Documentation pages.
Extracts Document and Section hierarchy, and identifies entity links/references.
"""

import re
from typing import Dict, Any, Optional, List
from .base import BaseParser, IngestionResult, ParsedEntity, ParsedRelation
from ..controlled_vocab.registry import VocabularyRegistry


class MarkdownWikiParser(BaseParser):
    def __init__(self, vocab_registry: Optional[VocabularyRegistry] = None):
        self.vocab_registry = vocab_registry

    def parse(self, content: str, source_identifier: str, **kwargs) -> IngestionResult:
        result = IngestionResult(
            source_type="markdown_wiki",
            source_identifier=source_identifier,
            metadata={}
        )

        # 1. Extract Title
        title = kwargs.get("title")
        if not title:
            title_match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            if title_match:
                title = title_match.group(1).strip()
            else:
                title = source_identifier.split("/")[-1].replace(".md", "").replace("_", " ").title()

        doc_id = f"urn:doc:wiki:{source_identifier.split('/')[-1].replace('.md', '').lower()}"
        result.add_entity(ParsedEntity(
            id=doc_id,
            label="Document",
            properties={
                "id": doc_id,
                "title": title,
                "doc_type": "internal_wiki",
                "source_path": source_identifier,
                "version": kwargs.get("version", "1.0")
            },
            taxonomy_concept_id="tax:asset:knowledge:wiki"
        ))

        # 2. Extract Sections based on Markdown headings
        lines = content.splitlines()
        section_stack: List[Dict[str, Any]] = [] # stack of (level, section_id)
        current_section: Optional[Dict[str, Any]] = None
        current_content_lines: List[str] = []
        sec_counter = 1

        def commit_section():
            nonlocal current_section, current_content_lines
            if current_section:
                body = "\n".join(current_content_lines).strip()
                current_section["properties"]["content"] = body[:500] # store concise snippet
                result.add_entity(ParsedEntity(
                    id=current_section["id"],
                    label="Section",
                    properties=current_section["properties"],
                    taxonomy_concept_id="tax:asset:knowledge:section"
                ))
                # Link Document -> Section
                result.add_relation(ParsedRelation(
                    rel_type="HAS_SECTION",
                    source_id=doc_id,
                    source_label="Document",
                    target_id=current_section["id"],
                    target_label="Section"
                ))
                # Link to parent section if nested
                if current_section.get("parent_id"):
                    result.add_relation(ParsedRelation(
                        rel_type="SUBSECTION_OF",
                        source_id=current_section["id"],
                        source_label="Section",
                        target_id=current_section["parent_id"],
                        target_label="Section"
                    ))

                # Look for entity mentions in section body (e.g., table 'xyz' or service 'abc')
                self._detect_entity_references(current_section["id"], body, result)
                current_section = None
                current_content_lines = []

        heading_regex = re.compile(r"^(#{1,6})\s+(.+)$")
        for line in lines:
            h_match = heading_regex.match(line)
            if h_match:
                commit_section()
                level = len(h_match.group(1))
                sec_title = h_match.group(2).strip()
                sec_id = f"{doc_id}:sec:{sec_counter}"
                sec_counter += 1

                # Find parent in stack
                while section_stack and section_stack[-1]["level"] >= level:
                    section_stack.pop()

                parent_id = section_stack[-1]["id"] if section_stack else None

                current_section = {
                    "id": sec_id,
                    "level": level,
                    "parent_id": parent_id,
                    "properties": {
                        "id": sec_id,
                        "title": sec_title,
                        "level": level,
                        "content": ""
                    }
                }
                section_stack.append({"level": level, "id": sec_id})
            else:
                if current_section:
                    current_content_lines.append(line)

        commit_section()

        # Check document-level entity links
        self._detect_entity_references(doc_id, content, result, is_doc=True)

        return result

    def _detect_entity_references(self, source_id: str, text: str, result: IngestionResult, is_doc: bool = False) -> None:
        """Deterministically extracts mentions like table `orders` or service `billing`."""
        # Pattern 1: explicit tags like `table: <name>` or `@table:<name>` or `service: <name>`
        table_mentions = re.findall(r"(?:table|table\s*name)\s*[:=]?\s*[`'\"]?([a-zA-Z0-9_]+)[`'\"]?", text, re.IGNORECASE)
        for t_name in set(table_mentions):
            t_name_lower = t_name.lower()
            if t_name_lower in ("the", "a", "an", "is", "of", "and"):
                continue
            table_id = f"urn:db:main_db:table:{t_name_lower}"
            result.add_relation(ParsedRelation(
                rel_type="DOCUMENTS_ENTITY",
                source_id=source_id,
                source_label="Document" if is_doc else "Section",
                target_id=table_id,
                target_label="Table"
            ))

        service_mentions = re.findall(r"(?:service|microservice)\s*[:=]?\s*[`'\"]?([a-zA-Z0-9_]+)[`'\"]?", text, re.IGNORECASE)
        for s_name in set(service_mentions):
            s_name_lower = s_name.lower()
            if s_name_lower in ("the", "a", "an", "is", "of", "and"):
                continue
            service_id = f"urn:service:{s_name_lower}"
            result.add_relation(ParsedRelation(
                rel_type="DOCUMENTS_ENTITY",
                source_id=source_id,
                source_label="Document" if is_doc else "Section",
                target_id=service_id,
                target_label="Service"
            ))
