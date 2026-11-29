"""
Default standard controlled vocabularies for enterprise data, schemas, APIs, and documentation.
"""

from .models import VocabularyTerm, ControlledVocabulary, TermStatus


def get_default_vocabularies() -> list[ControlledVocabulary]:
    # 1. Data Types Vocabulary
    data_types = ControlledVocabulary(
        domain="data_type",
        description="Canonical primitive and complex data types across databases, APIs, and schemas"
    )
    terms_dt = [
        VocabularyTerm(
            id="vocab:data_type:string",
            canonical_name="string",
            preferred_label="String",
            synonyms=["varchar", "text", "char", "str", "nvarchar", "character varying"],
            domain="data_type",
            definition="Textual alphanumeric sequence"
        ),
        VocabularyTerm(
            id="vocab:data_type:integer",
            canonical_name="integer",
            preferred_label="Integer",
            synonyms=["int", "int4", "int8", "bigint", "smallint", "tinyint", "long"],
            domain="data_type",
            definition="Whole numeric value without fraction"
        ),
        VocabularyTerm(
            id="vocab:data_type:decimal",
            canonical_name="decimal",
            preferred_label="Decimal",
            synonyms=["float", "double", "numeric", "real", "precision"],
            domain="data_type",
            definition="Floating point or fixed-precision numeric value"
        ),
        VocabularyTerm(
            id="vocab:data_type:boolean",
            canonical_name="boolean",
            preferred_label="Boolean",
            synonyms=["bool", "bit"],
            domain="data_type",
            definition="Binary truth value (true/false)"
        ),
        VocabularyTerm(
            id="vocab:data_type:timestamp",
            canonical_name="timestamp",
            preferred_label="Timestamp",
            synonyms=["datetime", "date_time", "timestamptz", "date"],
            domain="data_type",
            definition="Temporal date and time representation"
        ),
        VocabularyTerm(
            id="vocab:data_type:json",
            canonical_name="json",
            preferred_label="JSON / Object",
            synonyms=["jsonb", "object", "map", "dict", "record"],
            domain="data_type",
            definition="Structured nested JSON document or key-value map"
        ),
        VocabularyTerm(
            id="vocab:data_type:array",
            canonical_name="array",
            preferred_label="Array / List",
            synonyms=["list", "sequence", "vector"],
            domain="data_type",
            definition="Ordered collection of items"
        ),
    ]
    for t in terms_dt:
        data_types.add_term(t)

    # 2. Lifecycle & Entity Statuses
    lifecycle = ControlledVocabulary(
        domain="lifecycle_status",
        description="Lifecycle and operational statuses of services, tables, APIs, and workflows"
    )
    terms_lc = [
        VocabularyTerm(
            id="vocab:lifecycle:active",
            canonical_name="active",
            preferred_label="Active / Production",
            synonyms=["prod", "production", "live", "running", "available", "enabled"],
            domain="lifecycle_status",
            definition="Operational and accepted for live traffic or production usage"
        ),
        VocabularyTerm(
            id="vocab:lifecycle:deprecated",
            canonical_name="deprecated",
            preferred_label="Deprecated",
            synonyms=["sunset", "phase_out", "legacy", "obsolete"],
            domain="lifecycle_status",
            definition="Scheduled for decommissioning; avoid new integrations"
        ),
        VocabularyTerm(
            id="vocab:lifecycle:draft",
            canonical_name="draft",
            preferred_label="Draft / Under Development",
            synonyms=["wip", "experimental", "dev", "staging", "provisional"],
            domain="lifecycle_status",
            definition="Work in progress, subject to breaking alterations"
        ),
    ]
    for t in terms_lc:
        lifecycle.add_term(t)

    # 3. Security & Sensitivity
    security = ControlledVocabulary(
        domain="security_classification",
        description="Data sensitivity and confidentiality classifications"
    )
    terms_sec = [
        VocabularyTerm(
            id="vocab:security:public",
            canonical_name="public",
            preferred_label="Public",
            synonyms=["open", "unrestricted"],
            domain="security_classification",
            definition="Data that may be freely disclosed"
        ),
        VocabularyTerm(
            id="vocab:security:internal",
            canonical_name="internal",
            preferred_label="Internal Only",
            synonyms=["confidential", "corporate_confidential"],
            domain="security_classification",
            definition="Internal organizational data"
        ),
        VocabularyTerm(
            id="vocab:security:pii",
            canonical_name="pii",
            preferred_label="Personally Identifiable Information",
            synonyms=["sensitive", "gdpr", "hipaa", "restricted"],
            domain="security_classification",
            definition="Direct or indirect personal identifiable information"
        ),
    ]
    for t in terms_sec:
        security.add_term(t)

    return [data_types, lifecycle, security]
