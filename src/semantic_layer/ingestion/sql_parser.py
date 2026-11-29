"""
Deterministic SQL Schema & DDL Parser.
Extracts Database, Table, and Column entities, alongside primary keys,
foreign keys, and data-type normalization via controlled vocabularies.
"""

import re
from typing import Dict, Any, Optional, List
from .base import BaseParser, IngestionResult, ParsedEntity, ParsedRelation
from ..controlled_vocab.registry import VocabularyRegistry


class SQLSchemaParser(BaseParser):
    def __init__(self, vocab_registry: Optional[VocabularyRegistry] = None, default_db_name: str = "main_db"):
        self.vocab_registry = vocab_registry
        self.default_db_name = default_db_name

    def parse(self, content: str, source_identifier: str, **kwargs) -> IngestionResult:
        db_name = kwargs.get("db_name", self.default_db_name)
        result = IngestionResult(
            source_type="sql_ddl",
            source_identifier=source_identifier,
            metadata={"database": db_name}
        )

        db_id = f"urn:db:{db_name}"
        result.add_entity(ParsedEntity(
            id=db_id,
            label="Database",
            properties={
                "id": db_id,
                "name": db_name,
                "engine": kwargs.get("engine", "postgresql"),
                "description": f"Extracted from {source_identifier}"
            },
            taxonomy_concept_id="tax:asset:structured:database"
        ))

        # Regular expressions for SQL DDL
        # 1. Strip comments
        cleaned = re.sub(r"--[^\n]*", "", content)
        cleaned = re.sub(r"/\*.*?\*/", "", cleaned, flags=re.DOTALL)

        # 2. Extract CREATE TABLE statements
        table_pattern = re.compile(
            r"CREATE\s+TABLE(?:\s+IF\s+NOT\s+EXISTS)?\s+([a-zA-Z0-9_\.\"]+)\s*\((.*?)\);",
            re.IGNORECASE | re.DOTALL
        )

        for match in table_pattern.finditer(cleaned):
            raw_table_name = match.group(1).replace('"', '').strip()
            table_body = match.group(2).strip()

            schema_part = "public"
            table_part = raw_table_name
            if "." in raw_table_name:
                parts = raw_table_name.split(".", 1)
                schema_part, table_part = parts[0], parts[1]

            table_id = f"urn:db:{db_name}:table:{table_part.lower()}"
            table_entity = ParsedEntity(
                id=table_id,
                label="Table",
                properties={
                    "id": table_id,
                    "name": table_part.lower(),
                    "schema_name": schema_part.lower(),
                    "description": f"Relational table {raw_table_name}",
                    "is_view": False
                },
                taxonomy_concept_id="tax:asset:structured:table"
            )
            result.add_entity(table_entity)

            # Link DB -> Table
            result.add_relation(ParsedRelation(
                rel_type="CONTAINS_TABLE",
                source_id=db_id,
                source_label="Database",
                target_id=table_id,
                target_label="Table"
            ))

            # Parse lines in table body (columns & constraints)
            col_lines = self._split_table_body(table_body)
            fk_constraints: List[Dict[str, str]] = []
            pk_columns: set = set()

            # First pass: find explicit table constraints (PRIMARY KEY (...), FOREIGN KEY (...) REFERENCES ...)
            for line in col_lines:
                line_clean = line.strip().upper()
                if line_clean.startswith("PRIMARY KEY"):
                    pk_match = re.search(r"PRIMARY\s+KEY\s*\(([^\)]+)\)", line, re.IGNORECASE)
                    if pk_match:
                        for col in pk_match.group(1).split(","):
                            pk_columns.add(col.replace('"', '').strip().lower())
                elif line_clean.startswith("FOREIGN KEY") or "REFERENCES" in line_clean:
                    fk_match = re.search(
                        r"(?:CONSTRAINT\s+([a-zA-Z0-9_]+)\s+)?FOREIGN\s+KEY\s*\(([^\)]+)\)\s+REFERENCES\s+([a-zA-Z0-9_\.\"]+)\s*\(([^\)]+)\)",
                        line,
                        re.IGNORECASE
                    )
                    if fk_match:
                        c_name = fk_match.group(1) or f"fk_{table_part.lower()}"
                        src_col = fk_match.group(2).replace('"', '').strip().lower()
                        ref_tbl = fk_match.group(3).replace('"', '').strip().lower()
                        ref_col = fk_match.group(4).replace('"', '').strip().lower()
                        fk_constraints.append({
                            "name": c_name,
                            "source_col": src_col,
                            "ref_table": ref_tbl.split(".")[-1],
                            "ref_col": ref_col
                        })

            # Second pass: columns
            ordinal = 1
            for line in col_lines:
                line_str = line.strip()
                if not line_str:
                    continue
                first_word = line_str.split()[0].upper()
                if first_word in ("PRIMARY", "FOREIGN", "CONSTRAINT", "UNIQUE", "CHECK"):
                    continue

                parts = line_str.split()
                if len(parts) < 2:
                    continue
                col_name = parts[0].replace('"', '').lower()
                raw_type = parts[1].replace(',', '').strip().lower()

                # Check inline constraints
                is_pk = col_name in pk_columns or "PRIMARY KEY" in line_str.upper()
                is_nullable = "NOT NULL" not in line_str.upper() and not is_pk

                # Canonicalize data type via controlled vocabularies if available
                canonical_type = raw_type
                vocab_term_id = None
                if self.vocab_registry:
                    term = self.vocab_registry.resolve(raw_type, domain="data_type")
                    if term:
                        canonical_type = term.canonical_name
                        vocab_term_id = term.id

                col_id = f"urn:db:{db_name}:table:{table_part.lower()}:col:{col_name}"
                col_entity = ParsedEntity(
                    id=col_id,
                    label="Column",
                    properties={
                        "id": col_id,
                        "name": col_name,
                        "data_type": canonical_type,
                        "nullable": is_nullable,
                        "is_primary_key": is_pk,
                        "description": f"Column {col_name} on {table_part}"
                    },
                    taxonomy_concept_id="tax:asset:structured:column",
                    vocabulary_term_ids=[vocab_term_id] if vocab_term_id else []
                )
                result.add_entity(col_entity)

                # Link Table -> Column
                result.add_relation(ParsedRelation(
                    rel_type="HAS_COLUMN",
                    source_id=table_id,
                    source_label="Table",
                    target_id=col_id,
                    target_label="Column",
                    properties={"ordinal_position": ordinal}
                ))
                ordinal += 1

                # Check inline foreign key e.g. col INT REFERENCES other_table(id)
                inline_fk = re.search(r"REFERENCES\s+([a-zA-Z0-9_\.\"]+)\s*\(([^\)]+)\)", line_str, re.IGNORECASE)
                if inline_fk:
                    ref_tbl = inline_fk.group(1).replace('"', '').strip().lower().split(".")[-1]
                    ref_col = inline_fk.group(2).replace('"', '').strip().lower()
                    target_col_id = f"urn:db:{db_name}:table:{ref_tbl}:col:{ref_col}"
                    result.add_relation(ParsedRelation(
                        rel_type="REFERENCES_COLUMN",
                        source_id=col_id,
                        source_label="Column",
                        target_id=target_col_id,
                        target_label="Column",
                        properties={"constraint_name": f"fk_{table_part.lower()}_{col_name}"}
                    ))

            # Add relations from explicit FK constraints
            for fk in fk_constraints:
                src_col_id = f"urn:db:{db_name}:table:{table_part.lower()}:col:{fk['source_col']}"
                tgt_col_id = f"urn:db:{db_name}:table:{fk['ref_table']}:col:{fk['ref_col']}"
                result.add_relation(ParsedRelation(
                    rel_type="REFERENCES_COLUMN",
                    source_id=src_col_id,
                    source_label="Column",
                    target_id=tgt_col_id,
                    target_label="Column",
                    properties={"constraint_name": fk["name"]}
                ))

        return result

    def _split_table_body(self, body: str) -> List[str]:
        """Splits SQL table body by comma while respecting parentheses."""
        items: List[str] = []
        depth = 0
        current: List[str] = []
        for char in body:
            if char == '(':
                depth += 1
                current.append(char)
            elif char == ')':
                depth -= 1
                current.append(char)
            elif char == ',' and depth == 0:
                items.append("".join(current).strip())
                current = []
            else:
                current.append(char)
        if current:
            items.append("".join(current).strip())
        return items
