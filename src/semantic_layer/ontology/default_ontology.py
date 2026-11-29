"""
Default Property Graph Ontology for multi-modal knowledge ingestion
(Databases/SQL, APIs/JSON, Wikis/Markdown, Technical Manuals/PDFs).
"""

from .models import (
    PropertyGraphSchema,
    EntityTypeDefinition,
    RelationTypeDefinition,
    PropertyDefinition,
    DataType,
    Cardinality
)


def get_default_ontology() -> PropertyGraphSchema:
    schema = PropertyGraphSchema(
        name="Enterprise Agentic Knowledge Graph Ontology",
        version="1.0.0"
    )

    # -------------------------------------------------------------
    # 1. ENTITY TYPES (Node Labels)
    # -------------------------------------------------------------

    # Database
    schema.add_entity_type(EntityTypeDefinition(
        label="Database",
        description="A relational or analytical database catalog instance",
        primary_key="id",
        properties={
            "id": PropertyDefinition(name="id", data_type=DataType.STRING, required=True, unique=True),
            "name": PropertyDefinition(name="name", data_type=DataType.STRING, required=True, indexed=True),
            "engine": PropertyDefinition(name="engine", data_type=DataType.STRING, default_value="postgres"),
            "description": PropertyDefinition(name="description", data_type=DataType.STRING),
        }
    ))

    # Table
    schema.add_entity_type(EntityTypeDefinition(
        label="Table",
        description="A relational database table or view",
        primary_key="id",
        properties={
            "id": PropertyDefinition(name="id", data_type=DataType.STRING, required=True, unique=True),
            "name": PropertyDefinition(name="name", data_type=DataType.STRING, required=True, indexed=True),
            "schema_name": PropertyDefinition(name="schema_name", data_type=DataType.STRING, default_value="public"),
            "description": PropertyDefinition(name="description", data_type=DataType.STRING),
            "is_view": PropertyDefinition(name="is_view", data_type=DataType.BOOLEAN, default_value=False),
        }
    ))

    # Column
    schema.add_entity_type(EntityTypeDefinition(
        label="Column",
        description="An attribute or field in a database table",
        primary_key="id",
        properties={
            "id": PropertyDefinition(name="id", data_type=DataType.STRING, required=True, unique=True),
            "name": PropertyDefinition(name="name", data_type=DataType.STRING, required=True, indexed=True),
            "data_type": PropertyDefinition(name="data_type", data_type=DataType.STRING, required=True),
            "nullable": PropertyDefinition(name="nullable", data_type=DataType.BOOLEAN, default_value=True),
            "is_primary_key": PropertyDefinition(name="is_primary_key", data_type=DataType.BOOLEAN, default_value=False),
            "description": PropertyDefinition(name="description", data_type=DataType.STRING),
        }
    ))

    # Service
    schema.add_entity_type(EntityTypeDefinition(
        label="Service",
        description="A microservice, application, or system component",
        primary_key="id",
        properties={
            "id": PropertyDefinition(name="id", data_type=DataType.STRING, required=True, unique=True),
            "name": PropertyDefinition(name="name", data_type=DataType.STRING, required=True, indexed=True),
            "version": PropertyDefinition(name="version", data_type=DataType.STRING),
            "description": PropertyDefinition(name="description", data_type=DataType.STRING),
        }
    ))

    # ApiEndpoint
    schema.add_entity_type(EntityTypeDefinition(
        label="ApiEndpoint",
        description="An HTTP/REST or RPC API route",
        primary_key="id",
        properties={
            "id": PropertyDefinition(name="id", data_type=DataType.STRING, required=True, unique=True),
            "path": PropertyDefinition(name="path", data_type=DataType.STRING, required=True, indexed=True),
            "method": PropertyDefinition(name="method", data_type=DataType.STRING, required=True),
            "summary": PropertyDefinition(name="summary", data_type=DataType.STRING),
            "status_code": PropertyDefinition(name="status_code", data_type=DataType.INTEGER),
        }
    ))

    # Document (Wiki, Manual, PDF)
    schema.add_entity_type(EntityTypeDefinition(
        label="Document",
        description="A technical document, manual, policy, or wiki page",
        primary_key="id",
        properties={
            "id": PropertyDefinition(name="id", data_type=DataType.STRING, required=True, unique=True),
            "title": PropertyDefinition(name="title", data_type=DataType.STRING, required=True, indexed=True),
            "doc_type": PropertyDefinition(name="doc_type", data_type=DataType.STRING, required=True),
            "source_path": PropertyDefinition(name="source_path", data_type=DataType.STRING),
            "version": PropertyDefinition(name="version", data_type=DataType.STRING),
        }
    ))

    # Section
    schema.add_entity_type(EntityTypeDefinition(
        label="Section",
        description="A subsection or chapter in a document or manual",
        primary_key="id",
        properties={
            "id": PropertyDefinition(name="id", data_type=DataType.STRING, required=True, unique=True),
            "title": PropertyDefinition(name="title", data_type=DataType.STRING, required=True),
            "level": PropertyDefinition(name="level", data_type=DataType.INTEGER, default_value=1),
            "content": PropertyDefinition(name="content", data_type=DataType.STRING),
        }
    ))

    # ControlledConcept
    schema.add_entity_type(EntityTypeDefinition(
        label="Concept",
        description="A canonical vocabulary term or taxonomy concept",
        primary_key="id",
        properties={
            "id": PropertyDefinition(name="id", data_type=DataType.STRING, required=True, unique=True),
            "name": PropertyDefinition(name="name", data_type=DataType.STRING, required=True, indexed=True),
            "canonical_label": PropertyDefinition(name="canonical_label", data_type=DataType.STRING, required=True),
            "domain": PropertyDefinition(name="domain", data_type=DataType.STRING, required=True),
            "definition": PropertyDefinition(name="definition", data_type=DataType.STRING),
        }
    ))

    # -------------------------------------------------------------
    # 2. RELATIONSHIP TYPES (Edge Labels)
    # -------------------------------------------------------------

    # Database -> Table
    schema.add_relation_type(RelationTypeDefinition(
        rel_type="CONTAINS_TABLE",
        source_label="Database",
        target_label="Table",
        cardinality=Cardinality.ONE_TO_MANY,
        description="Database hosts the specified table"
    ))

    # Table -> Column
    schema.add_relation_type(RelationTypeDefinition(
        rel_type="HAS_COLUMN",
        source_label="Table",
        target_label="Column",
        cardinality=Cardinality.ONE_TO_MANY,
        description="Table contains the attribute column",
        properties={
            "ordinal_position": PropertyDefinition(name="ordinal_position", data_type=DataType.INTEGER)
        }
    ))

    # Column -> Column (Foreign Key reference)
    schema.add_relation_type(RelationTypeDefinition(
        rel_type="REFERENCES_COLUMN",
        source_label="Column",
        target_label="Column",
        cardinality=Cardinality.MANY_TO_ONE,
        description="Foreign key constraint relationship",
        properties={
            "constraint_name": PropertyDefinition(name="constraint_name", data_type=DataType.STRING)
        }
    ))

    # Service -> ApiEndpoint
    schema.add_relation_type(RelationTypeDefinition(
        rel_type="EXPOSES_ENDPOINT",
        source_label="Service",
        target_label="ApiEndpoint",
        cardinality=Cardinality.ONE_TO_MANY,
        description="Service provides this API endpoint"
    ))

    # ApiEndpoint -> Table (Interactions)
    schema.add_relation_type(RelationTypeDefinition(
        rel_type="ACCESSES_TABLE",
        source_label="ApiEndpoint",
        target_label="Table",
        cardinality=Cardinality.MANY_TO_MANY,
        description="Endpoint queries or alters data in table",
        properties={
            "operation": PropertyDefinition(name="operation", data_type=DataType.STRING) # READ / WRITE
        }
    ))

    # Document -> Section
    schema.add_relation_type(RelationTypeDefinition(
        rel_type="HAS_SECTION",
        source_label="Document",
        target_label="Section",
        cardinality=Cardinality.ONE_TO_MANY,
        description="Document contains hierarchical section"
    ))

    # Section -> Section (Nested subsections)
    schema.add_relation_type(RelationTypeDefinition(
        rel_type="SUBSECTION_OF",
        source_label="Section",
        target_label="Section",
        cardinality=Cardinality.MANY_TO_ONE,
        description="Parent-child nested section structure"
    ))

    # Document/Section -> Entities (Documentation links)
    schema.add_relation_type(RelationTypeDefinition(
        rel_type="DOCUMENTS_ENTITY",
        source_label="Document",
        target_label="Table",
        cardinality=Cardinality.MANY_TO_MANY,
        description="Document specifies architecture or schema of the table"
    ))
    schema.add_relation_type(RelationTypeDefinition(
        rel_type="DOCUMENTS_ENTITY",
        source_label="Document",
        target_label="Service",
        cardinality=Cardinality.MANY_TO_MANY,
        description="Document describes the service"
    ))
    schema.add_relation_type(RelationTypeDefinition(
        rel_type="DOCUMENTS_ENTITY",
        source_label="Section",
        target_label="ApiEndpoint",
        cardinality=Cardinality.MANY_TO_MANY,
        description="Section details the usage and protocol of the endpoint"
    ))

    # Concept associations (Controlled Vocabulary / Taxonomy)
    for ent_label in ["Table", "Column", "Service", "ApiEndpoint", "Document"]:
        schema.add_relation_type(RelationTypeDefinition(
            rel_type="CLASSIFIED_AS",
            source_label=ent_label,
            target_label="Concept",
            cardinality=Cardinality.MANY_TO_MANY,
            description=f"Links {ent_label} to a standardized semantic taxonomy concept or vocabulary term"
        ))

    # Concept -> Concept (Taxonomy broader / narrower / IS_A)
    schema.add_relation_type(RelationTypeDefinition(
        rel_type="NARROWER_THAN",
        source_label="Concept",
        target_label="Concept",
        cardinality=Cardinality.MANY_TO_ONE,
        description="Taxonomic hierarchical classification: child concept is narrower than parent"
    ))

    return schema
