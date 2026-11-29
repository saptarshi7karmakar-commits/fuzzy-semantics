"""
Default enterprise taxonomy defining information assets, API services, and documentation hierarchies.
"""

from .models import TaxonomyNode, TaxonomyTree


def get_default_taxonomies() -> list[TaxonomyTree]:
    # 1. Enterprise Asset Taxonomy
    asset_tree = TaxonomyTree(
        id="tax:enterprise_assets",
        name="Enterprise Information Assets Taxonomy",
        root_id="tax:asset:root"
    )

    nodes = [
        TaxonomyNode(
            id="tax:asset:root",
            name="information_asset",
            label="Information Asset",
            parent_id=None,
            description="Root of all cataloged enterprise digital assets"
        ),
        # Level 1: Structured Data
        TaxonomyNode(
            id="tax:asset:structured",
            name="structured_data",
            label="Structured Data",
            parent_id="tax:asset:root",
            description="Relational, columnar, or tabular data schemas"
        ),
        TaxonomyNode(
            id="tax:asset:structured:database",
            name="relational_database",
            label="Relational Database",
            parent_id="tax:asset:structured",
            description="RDBMS instance or catalog"
        ),
        TaxonomyNode(
            id="tax:asset:structured:table",
            name="database_table",
            label="Database Table",
            parent_id="tax:asset:structured:database",
            description="Relational database table entity"
        ),
        TaxonomyNode(
            id="tax:asset:structured:column",
            name="table_column",
            label="Table Column",
            parent_id="tax:asset:structured:table",
            description="Column or field attribute within a table"
        ),
        # Level 1: Interface & Services
        TaxonomyNode(
            id="tax:asset:interface",
            name="interface_service",
            label="Interfaces and Services",
            parent_id="tax:asset:root",
            description="APIs, endpoints, event streams, and message buses"
        ),
        TaxonomyNode(
            id="tax:asset:interface:api",
            name="rest_api",
            label="REST API",
            parent_id="tax:asset:interface",
            description="HTTP RESTful service endpoint collection"
        ),
        TaxonomyNode(
            id="tax:asset:interface:endpoint",
            name="api_endpoint",
            label="API Endpoint",
            parent_id="tax:asset:interface:api",
            description="Specific HTTP route and operation (e.g. GET /inventory)"
        ),
        # Level 1: Unstructured & Knowledge
        TaxonomyNode(
            id="tax:asset:knowledge",
            name="knowledge_document",
            label="Knowledge Document",
            parent_id="tax:asset:root",
            description="Human-written textual materials, manuals, and wikis"
        ),
        TaxonomyNode(
            id="tax:asset:knowledge:wiki",
            name="internal_wiki",
            label="Internal Wiki / Markdown",
            parent_id="tax:asset:knowledge",
            description="Living documentation pages in Markdown / Confluence"
        ),
        TaxonomyNode(
            id="tax:asset:knowledge:manual",
            name="technical_manual",
            label="Technical Manual / Spec",
            parent_id="tax:asset:knowledge",
            description="Formal standard operating procedures, PDF guides, architecture specs"
        ),
        TaxonomyNode(
            id="tax:asset:knowledge:section",
            name="document_section",
            label="Document Section",
            parent_id="tax:asset:knowledge",
            description="Granular section or heading within a technical document"
        ),
    ]

    for node in nodes:
        asset_tree.add_node(node)

    return [asset_tree]
