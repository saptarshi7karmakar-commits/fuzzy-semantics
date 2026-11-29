// ===========================================================================
// AUTO-GENERATED DETERMINISTIC CYPHER SCRIPT FOR NEO4J (LABELED PROPERTY GRAPH)
// ===========================================================================

// --- 1. CONSTRAINTS & INDEXES ---
CREATE CONSTRAINT constraint_apiendpoint_id IF NOT EXISTS FOR (n:ApiEndpoint) REQUIRE n.id IS UNIQUE;
CREATE INDEX index_apiendpoint_path IF NOT EXISTS FOR (n:ApiEndpoint) ON (n.path);
CREATE CONSTRAINT constraint_column_id IF NOT EXISTS FOR (n:Column) REQUIRE n.id IS UNIQUE;
CREATE INDEX index_column_name IF NOT EXISTS FOR (n:Column) ON (n.name);
CREATE CONSTRAINT constraint_concept_id IF NOT EXISTS FOR (n:Concept) REQUIRE n.id IS UNIQUE;
CREATE INDEX index_concept_name IF NOT EXISTS FOR (n:Concept) ON (n.name);
CREATE CONSTRAINT constraint_database_id IF NOT EXISTS FOR (n:Database) REQUIRE n.id IS UNIQUE;
CREATE INDEX index_database_name IF NOT EXISTS FOR (n:Database) ON (n.name);
CREATE CONSTRAINT constraint_document_id IF NOT EXISTS FOR (n:Document) REQUIRE n.id IS UNIQUE;
CREATE INDEX index_document_title IF NOT EXISTS FOR (n:Document) ON (n.title);
CREATE CONSTRAINT constraint_section_id IF NOT EXISTS FOR (n:Section) REQUIRE n.id IS UNIQUE;
CREATE CONSTRAINT constraint_service_id IF NOT EXISTS FOR (n:Service) REQUIRE n.id IS UNIQUE;
CREATE INDEX index_service_name IF NOT EXISTS FOR (n:Service) ON (n.name);
CREATE CONSTRAINT constraint_table_id IF NOT EXISTS FOR (n:Table) REQUIRE n.id IS UNIQUE;
CREATE INDEX index_table_name IF NOT EXISTS FOR (n:Table) ON (n.name);

// --- 2. GRAPH DATA (MERGE STATEMENTS) ---
// Merge node ApiEndpoint (urn:service:library_inventory_service:endpoint:GET:api/v1/books)
MERGE (n:ApiEndpoint {id: 'urn:service:library_inventory_service:endpoint:GET:api/v1/books'})
ON CREATE SET n += {"id": "urn:service:library_inventory_service:endpoint:GET:api/v1/books", "method": "GET", "path": "/api/v1/books", "status_code": 200, "summary": "List all cataloged books with availability statuses"}
ON MATCH SET n += {"id": "urn:service:library_inventory_service:endpoint:GET:api/v1/books", "method": "GET", "path": "/api/v1/books", "status_code": 200, "summary": "List all cataloged books with availability statuses"};

// Merge node ApiEndpoint (urn:service:library_inventory_service:endpoint:GET:api/v1/patrons)
MERGE (n:ApiEndpoint {id: 'urn:service:library_inventory_service:endpoint:GET:api/v1/patrons'})
ON CREATE SET n += {"id": "urn:service:library_inventory_service:endpoint:GET:api/v1/patrons", "method": "GET", "path": "/api/v1/patrons", "status_code": 200, "summary": "Retrieve patron membership profiles and loan histories"}
ON MATCH SET n += {"id": "urn:service:library_inventory_service:endpoint:GET:api/v1/patrons", "method": "GET", "path": "/api/v1/patrons", "status_code": 200, "summary": "Retrieve patron membership profiles and loan histories"};

// Merge node ApiEndpoint (urn:service:library_inventory_service:endpoint:POST:api/v1/books)
MERGE (n:ApiEndpoint {id: 'urn:service:library_inventory_service:endpoint:POST:api/v1/books'})
ON CREATE SET n += {"id": "urn:service:library_inventory_service:endpoint:POST:api/v1/books", "method": "POST", "path": "/api/v1/books", "status_code": 201, "summary": "Register a new book inbound into the catalog"}
ON MATCH SET n += {"id": "urn:service:library_inventory_service:endpoint:POST:api/v1/books", "method": "POST", "path": "/api/v1/books", "status_code": 201, "summary": "Register a new book inbound into the catalog"};

// Merge node ApiEndpoint (urn:service:library_inventory_service:endpoint:POST:api/v1/loans)
MERGE (n:ApiEndpoint {id: 'urn:service:library_inventory_service:endpoint:POST:api/v1/loans'})
ON CREATE SET n += {"id": "urn:service:library_inventory_service:endpoint:POST:api/v1/loans", "method": "POST", "path": "/api/v1/loans", "status_code": 201, "summary": "Process outbound checkout loan for a patron"}
ON MATCH SET n += {"id": "urn:service:library_inventory_service:endpoint:POST:api/v1/loans", "method": "POST", "path": "/api/v1/loans", "status_code": 201, "summary": "Process outbound checkout loan for a patron"};

// Merge node Column (urn:db:library_db:table:books:col:author)
MERGE (n:Column {id: 'urn:db:library_db:table:books:col:author'})
ON CREATE SET n += {"data_type": "varchar(255)", "description": "Column author on books", "id": "urn:db:library_db:table:books:col:author", "is_primary_key": false, "name": "author", "nullable": false}
ON MATCH SET n += {"data_type": "varchar(255)", "description": "Column author on books", "id": "urn:db:library_db:table:books:col:author", "is_primary_key": false, "name": "author", "nullable": false};

// Merge node Column (urn:db:library_db:table:books:col:created_at)
MERGE (n:Column {id: 'urn:db:library_db:table:books:col:created_at'})
ON CREATE SET n += {"data_type": "timestamp", "description": "Column created_at on books", "id": "urn:db:library_db:table:books:col:created_at", "is_primary_key": false, "name": "created_at", "nullable": true}
ON MATCH SET n += {"data_type": "timestamp", "description": "Column created_at on books", "id": "urn:db:library_db:table:books:col:created_at", "is_primary_key": false, "name": "created_at", "nullable": true};

// Merge node Column (urn:db:library_db:table:books:col:id)
MERGE (n:Column {id: 'urn:db:library_db:table:books:col:id'})
ON CREATE SET n += {"data_type": "varchar(64)", "description": "Column id on books", "id": "urn:db:library_db:table:books:col:id", "is_primary_key": true, "name": "id", "nullable": false}
ON MATCH SET n += {"data_type": "varchar(64)", "description": "Column id on books", "id": "urn:db:library_db:table:books:col:id", "is_primary_key": true, "name": "id", "nullable": false};

// Merge node Column (urn:db:library_db:table:books:col:isbn)
MERGE (n:Column {id: 'urn:db:library_db:table:books:col:isbn'})
ON CREATE SET n += {"data_type": "varchar(32)", "description": "Column isbn on books", "id": "urn:db:library_db:table:books:col:isbn", "is_primary_key": false, "name": "isbn", "nullable": false}
ON MATCH SET n += {"data_type": "varchar(32)", "description": "Column isbn on books", "id": "urn:db:library_db:table:books:col:isbn", "is_primary_key": false, "name": "isbn", "nullable": false};

// Merge node Column (urn:db:library_db:table:books:col:publication_year)
MERGE (n:Column {id: 'urn:db:library_db:table:books:col:publication_year'})
ON CREATE SET n += {"data_type": "integer", "description": "Column publication_year on books", "id": "urn:db:library_db:table:books:col:publication_year", "is_primary_key": false, "name": "publication_year", "nullable": true}
ON MATCH SET n += {"data_type": "integer", "description": "Column publication_year on books", "id": "urn:db:library_db:table:books:col:publication_year", "is_primary_key": false, "name": "publication_year", "nullable": true};

// Merge node Column (urn:db:library_db:table:books:col:status)
MERGE (n:Column {id: 'urn:db:library_db:table:books:col:status'})
ON CREATE SET n += {"data_type": "varchar(32)", "description": "Column status on books", "id": "urn:db:library_db:table:books:col:status", "is_primary_key": false, "name": "status", "nullable": false}
ON MATCH SET n += {"data_type": "varchar(32)", "description": "Column status on books", "id": "urn:db:library_db:table:books:col:status", "is_primary_key": false, "name": "status", "nullable": false};

// Merge node Column (urn:db:library_db:table:books:col:title)
MERGE (n:Column {id: 'urn:db:library_db:table:books:col:title'})
ON CREATE SET n += {"data_type": "varchar(255)", "description": "Column title on books", "id": "urn:db:library_db:table:books:col:title", "is_primary_key": false, "name": "title", "nullable": false}
ON MATCH SET n += {"data_type": "varchar(255)", "description": "Column title on books", "id": "urn:db:library_db:table:books:col:title", "is_primary_key": false, "name": "title", "nullable": false};

// Merge node Column (urn:db:library_db:table:loans:col:book_id)
MERGE (n:Column {id: 'urn:db:library_db:table:loans:col:book_id'})
ON CREATE SET n += {"data_type": "varchar(64)", "description": "Column book_id on loans", "id": "urn:db:library_db:table:loans:col:book_id", "is_primary_key": false, "name": "book_id", "nullable": false}
ON MATCH SET n += {"data_type": "varchar(64)", "description": "Column book_id on loans", "id": "urn:db:library_db:table:loans:col:book_id", "is_primary_key": false, "name": "book_id", "nullable": false};

// Merge node Column (urn:db:library_db:table:loans:col:borrowed_at)
MERGE (n:Column {id: 'urn:db:library_db:table:loans:col:borrowed_at'})
ON CREATE SET n += {"data_type": "timestamp", "description": "Column borrowed_at on loans", "id": "urn:db:library_db:table:loans:col:borrowed_at", "is_primary_key": false, "name": "borrowed_at", "nullable": false}
ON MATCH SET n += {"data_type": "timestamp", "description": "Column borrowed_at on loans", "id": "urn:db:library_db:table:loans:col:borrowed_at", "is_primary_key": false, "name": "borrowed_at", "nullable": false};

// Merge node Column (urn:db:library_db:table:loans:col:due_date)
MERGE (n:Column {id: 'urn:db:library_db:table:loans:col:due_date'})
ON CREATE SET n += {"data_type": "timestamp", "description": "Column due_date on loans", "id": "urn:db:library_db:table:loans:col:due_date", "is_primary_key": false, "name": "due_date", "nullable": false}
ON MATCH SET n += {"data_type": "timestamp", "description": "Column due_date on loans", "id": "urn:db:library_db:table:loans:col:due_date", "is_primary_key": false, "name": "due_date", "nullable": false};

// Merge node Column (urn:db:library_db:table:loans:col:id)
MERGE (n:Column {id: 'urn:db:library_db:table:loans:col:id'})
ON CREATE SET n += {"data_type": "varchar(64)", "description": "Column id on loans", "id": "urn:db:library_db:table:loans:col:id", "is_primary_key": true, "name": "id", "nullable": false}
ON MATCH SET n += {"data_type": "varchar(64)", "description": "Column id on loans", "id": "urn:db:library_db:table:loans:col:id", "is_primary_key": true, "name": "id", "nullable": false};

// Merge node Column (urn:db:library_db:table:loans:col:patron_id)
MERGE (n:Column {id: 'urn:db:library_db:table:loans:col:patron_id'})
ON CREATE SET n += {"data_type": "varchar(64)", "description": "Column patron_id on loans", "id": "urn:db:library_db:table:loans:col:patron_id", "is_primary_key": false, "name": "patron_id", "nullable": false}
ON MATCH SET n += {"data_type": "varchar(64)", "description": "Column patron_id on loans", "id": "urn:db:library_db:table:loans:col:patron_id", "is_primary_key": false, "name": "patron_id", "nullable": false};

// Merge node Column (urn:db:library_db:table:loans:col:returned_at)
MERGE (n:Column {id: 'urn:db:library_db:table:loans:col:returned_at'})
ON CREATE SET n += {"data_type": "timestamp", "description": "Column returned_at on loans", "id": "urn:db:library_db:table:loans:col:returned_at", "is_primary_key": false, "name": "returned_at", "nullable": true}
ON MATCH SET n += {"data_type": "timestamp", "description": "Column returned_at on loans", "id": "urn:db:library_db:table:loans:col:returned_at", "is_primary_key": false, "name": "returned_at", "nullable": true};

// Merge node Column (urn:db:library_db:table:patrons:col:email)
MERGE (n:Column {id: 'urn:db:library_db:table:patrons:col:email'})
ON CREATE SET n += {"data_type": "varchar(255)", "description": "Column email on patrons", "id": "urn:db:library_db:table:patrons:col:email", "is_primary_key": false, "name": "email", "nullable": false}
ON MATCH SET n += {"data_type": "varchar(255)", "description": "Column email on patrons", "id": "urn:db:library_db:table:patrons:col:email", "is_primary_key": false, "name": "email", "nullable": false};

// Merge node Column (urn:db:library_db:table:patrons:col:full_name)
MERGE (n:Column {id: 'urn:db:library_db:table:patrons:col:full_name'})
ON CREATE SET n += {"data_type": "varchar(255)", "description": "Column full_name on patrons", "id": "urn:db:library_db:table:patrons:col:full_name", "is_primary_key": false, "name": "full_name", "nullable": false}
ON MATCH SET n += {"data_type": "varchar(255)", "description": "Column full_name on patrons", "id": "urn:db:library_db:table:patrons:col:full_name", "is_primary_key": false, "name": "full_name", "nullable": false};

// Merge node Column (urn:db:library_db:table:patrons:col:id)
MERGE (n:Column {id: 'urn:db:library_db:table:patrons:col:id'})
ON CREATE SET n += {"data_type": "varchar(64)", "description": "Column id on patrons", "id": "urn:db:library_db:table:patrons:col:id", "is_primary_key": true, "name": "id", "nullable": false}
ON MATCH SET n += {"data_type": "varchar(64)", "description": "Column id on patrons", "id": "urn:db:library_db:table:patrons:col:id", "is_primary_key": true, "name": "id", "nullable": false};

// Merge node Column (urn:db:library_db:table:patrons:col:membership_tier)
MERGE (n:Column {id: 'urn:db:library_db:table:patrons:col:membership_tier'})
ON CREATE SET n += {"data_type": "varchar(32)", "description": "Column membership_tier on patrons", "id": "urn:db:library_db:table:patrons:col:membership_tier", "is_primary_key": false, "name": "membership_tier", "nullable": true}
ON MATCH SET n += {"data_type": "varchar(32)", "description": "Column membership_tier on patrons", "id": "urn:db:library_db:table:patrons:col:membership_tier", "is_primary_key": false, "name": "membership_tier", "nullable": true};

// Merge node Concept (tax:asset:interface)
MERGE (n:Concept {id: 'tax:asset:interface'})
ON CREATE SET n += {"canonical_label": "Interfaces and Services", "definition": "APIs, endpoints, event streams, and message buses", "domain": "taxonomy", "id": "tax:asset:interface", "name": "interface_service"}
ON MATCH SET n += {"canonical_label": "Interfaces and Services", "definition": "APIs, endpoints, event streams, and message buses", "domain": "taxonomy", "id": "tax:asset:interface", "name": "interface_service"};

// Merge node Concept (tax:asset:interface:api)
MERGE (n:Concept {id: 'tax:asset:interface:api'})
ON CREATE SET n += {"canonical_label": "REST API", "definition": "HTTP RESTful service endpoint collection", "domain": "taxonomy", "id": "tax:asset:interface:api", "name": "rest_api"}
ON MATCH SET n += {"canonical_label": "REST API", "definition": "HTTP RESTful service endpoint collection", "domain": "taxonomy", "id": "tax:asset:interface:api", "name": "rest_api"};

// Merge node Concept (tax:asset:interface:endpoint)
MERGE (n:Concept {id: 'tax:asset:interface:endpoint'})
ON CREATE SET n += {"canonical_label": "API Endpoint", "definition": "Specific HTTP route and operation (e.g. GET /inventory)", "domain": "taxonomy", "id": "tax:asset:interface:endpoint", "name": "api_endpoint"}
ON MATCH SET n += {"canonical_label": "API Endpoint", "definition": "Specific HTTP route and operation (e.g. GET /inventory)", "domain": "taxonomy", "id": "tax:asset:interface:endpoint", "name": "api_endpoint"};

// Merge node Concept (tax:asset:knowledge)
MERGE (n:Concept {id: 'tax:asset:knowledge'})
ON CREATE SET n += {"canonical_label": "Knowledge Document", "definition": "Human-written textual materials, manuals, and wikis", "domain": "taxonomy", "id": "tax:asset:knowledge", "name": "knowledge_document"}
ON MATCH SET n += {"canonical_label": "Knowledge Document", "definition": "Human-written textual materials, manuals, and wikis", "domain": "taxonomy", "id": "tax:asset:knowledge", "name": "knowledge_document"};

// Merge node Concept (tax:asset:knowledge:manual)
MERGE (n:Concept {id: 'tax:asset:knowledge:manual'})
ON CREATE SET n += {"canonical_label": "Technical Manual / Spec", "definition": "Formal standard operating procedures, PDF guides, architecture specs", "domain": "taxonomy", "id": "tax:asset:knowledge:manual", "name": "technical_manual"}
ON MATCH SET n += {"canonical_label": "Technical Manual / Spec", "definition": "Formal standard operating procedures, PDF guides, architecture specs", "domain": "taxonomy", "id": "tax:asset:knowledge:manual", "name": "technical_manual"};

// Merge node Concept (tax:asset:knowledge:section)
MERGE (n:Concept {id: 'tax:asset:knowledge:section'})
ON CREATE SET n += {"canonical_label": "Document Section", "definition": "Granular section or heading within a technical document", "domain": "taxonomy", "id": "tax:asset:knowledge:section", "name": "document_section"}
ON MATCH SET n += {"canonical_label": "Document Section", "definition": "Granular section or heading within a technical document", "domain": "taxonomy", "id": "tax:asset:knowledge:section", "name": "document_section"};

// Merge node Concept (tax:asset:knowledge:wiki)
MERGE (n:Concept {id: 'tax:asset:knowledge:wiki'})
ON CREATE SET n += {"canonical_label": "Internal Wiki / Markdown", "definition": "Living documentation pages in Markdown / Confluence", "domain": "taxonomy", "id": "tax:asset:knowledge:wiki", "name": "internal_wiki"}
ON MATCH SET n += {"canonical_label": "Internal Wiki / Markdown", "definition": "Living documentation pages in Markdown / Confluence", "domain": "taxonomy", "id": "tax:asset:knowledge:wiki", "name": "internal_wiki"};

// Merge node Concept (tax:asset:root)
MERGE (n:Concept {id: 'tax:asset:root'})
ON CREATE SET n += {"canonical_label": "Information Asset", "definition": "Root of all cataloged enterprise digital assets", "domain": "taxonomy", "id": "tax:asset:root", "name": "information_asset"}
ON MATCH SET n += {"canonical_label": "Information Asset", "definition": "Root of all cataloged enterprise digital assets", "domain": "taxonomy", "id": "tax:asset:root", "name": "information_asset"};

// Merge node Concept (tax:asset:structured)
MERGE (n:Concept {id: 'tax:asset:structured'})
ON CREATE SET n += {"canonical_label": "Structured Data", "definition": "Relational, columnar, or tabular data schemas", "domain": "taxonomy", "id": "tax:asset:structured", "name": "structured_data"}
ON MATCH SET n += {"canonical_label": "Structured Data", "definition": "Relational, columnar, or tabular data schemas", "domain": "taxonomy", "id": "tax:asset:structured", "name": "structured_data"};

// Merge node Concept (tax:asset:structured:column)
MERGE (n:Concept {id: 'tax:asset:structured:column'})
ON CREATE SET n += {"canonical_label": "Table Column", "definition": "Column or field attribute within a table", "domain": "taxonomy", "id": "tax:asset:structured:column", "name": "table_column"}
ON MATCH SET n += {"canonical_label": "Table Column", "definition": "Column or field attribute within a table", "domain": "taxonomy", "id": "tax:asset:structured:column", "name": "table_column"};

// Merge node Concept (tax:asset:structured:database)
MERGE (n:Concept {id: 'tax:asset:structured:database'})
ON CREATE SET n += {"canonical_label": "Relational Database", "definition": "RDBMS instance or catalog", "domain": "taxonomy", "id": "tax:asset:structured:database", "name": "relational_database"}
ON MATCH SET n += {"canonical_label": "Relational Database", "definition": "RDBMS instance or catalog", "domain": "taxonomy", "id": "tax:asset:structured:database", "name": "relational_database"};

// Merge node Concept (tax:asset:structured:table)
MERGE (n:Concept {id: 'tax:asset:structured:table'})
ON CREATE SET n += {"canonical_label": "Database Table", "definition": "Relational database table entity", "domain": "taxonomy", "id": "tax:asset:structured:table", "name": "database_table"}
ON MATCH SET n += {"canonical_label": "Database Table", "definition": "Relational database table entity", "domain": "taxonomy", "id": "tax:asset:structured:table", "name": "database_table"};

// Merge node Concept (vocab:data_type:array)
MERGE (n:Concept {id: 'vocab:data_type:array'})
ON CREATE SET n += {"canonical_label": "Array / List", "definition": "Ordered collection of items", "domain": "data_type", "id": "vocab:data_type:array", "name": "array"}
ON MATCH SET n += {"canonical_label": "Array / List", "definition": "Ordered collection of items", "domain": "data_type", "id": "vocab:data_type:array", "name": "array"};

// Merge node Concept (vocab:data_type:boolean)
MERGE (n:Concept {id: 'vocab:data_type:boolean'})
ON CREATE SET n += {"canonical_label": "Boolean", "definition": "Binary truth value (true/false)", "domain": "data_type", "id": "vocab:data_type:boolean", "name": "boolean"}
ON MATCH SET n += {"canonical_label": "Boolean", "definition": "Binary truth value (true/false)", "domain": "data_type", "id": "vocab:data_type:boolean", "name": "boolean"};

// Merge node Concept (vocab:data_type:decimal)
MERGE (n:Concept {id: 'vocab:data_type:decimal'})
ON CREATE SET n += {"canonical_label": "Decimal", "definition": "Floating point or fixed-precision numeric value", "domain": "data_type", "id": "vocab:data_type:decimal", "name": "decimal"}
ON MATCH SET n += {"canonical_label": "Decimal", "definition": "Floating point or fixed-precision numeric value", "domain": "data_type", "id": "vocab:data_type:decimal", "name": "decimal"};

// Merge node Concept (vocab:data_type:integer)
MERGE (n:Concept {id: 'vocab:data_type:integer'})
ON CREATE SET n += {"canonical_label": "Integer", "definition": "Whole numeric value without fraction", "domain": "data_type", "id": "vocab:data_type:integer", "name": "integer"}
ON MATCH SET n += {"canonical_label": "Integer", "definition": "Whole numeric value without fraction", "domain": "data_type", "id": "vocab:data_type:integer", "name": "integer"};

// Merge node Concept (vocab:data_type:json)
MERGE (n:Concept {id: 'vocab:data_type:json'})
ON CREATE SET n += {"canonical_label": "JSON / Object", "definition": "Structured nested JSON document or key-value map", "domain": "data_type", "id": "vocab:data_type:json", "name": "json"}
ON MATCH SET n += {"canonical_label": "JSON / Object", "definition": "Structured nested JSON document or key-value map", "domain": "data_type", "id": "vocab:data_type:json", "name": "json"};

// Merge node Concept (vocab:data_type:string)
MERGE (n:Concept {id: 'vocab:data_type:string'})
ON CREATE SET n += {"canonical_label": "String", "definition": "Textual alphanumeric sequence", "domain": "data_type", "id": "vocab:data_type:string", "name": "string"}
ON MATCH SET n += {"canonical_label": "String", "definition": "Textual alphanumeric sequence", "domain": "data_type", "id": "vocab:data_type:string", "name": "string"};

// Merge node Concept (vocab:data_type:timestamp)
MERGE (n:Concept {id: 'vocab:data_type:timestamp'})
ON CREATE SET n += {"canonical_label": "Timestamp", "definition": "Temporal date and time representation", "domain": "data_type", "id": "vocab:data_type:timestamp", "name": "timestamp"}
ON MATCH SET n += {"canonical_label": "Timestamp", "definition": "Temporal date and time representation", "domain": "data_type", "id": "vocab:data_type:timestamp", "name": "timestamp"};

// Merge node Concept (vocab:lifecycle:active)
MERGE (n:Concept {id: 'vocab:lifecycle:active'})
ON CREATE SET n += {"canonical_label": "Active / Production", "definition": "Operational and accepted for live traffic or production usage", "domain": "lifecycle_status", "id": "vocab:lifecycle:active", "name": "active"}
ON MATCH SET n += {"canonical_label": "Active / Production", "definition": "Operational and accepted for live traffic or production usage", "domain": "lifecycle_status", "id": "vocab:lifecycle:active", "name": "active"};

// Merge node Concept (vocab:lifecycle:deprecated)
MERGE (n:Concept {id: 'vocab:lifecycle:deprecated'})
ON CREATE SET n += {"canonical_label": "Deprecated", "definition": "Scheduled for decommissioning; avoid new integrations", "domain": "lifecycle_status", "id": "vocab:lifecycle:deprecated", "name": "deprecated"}
ON MATCH SET n += {"canonical_label": "Deprecated", "definition": "Scheduled for decommissioning; avoid new integrations", "domain": "lifecycle_status", "id": "vocab:lifecycle:deprecated", "name": "deprecated"};

// Merge node Concept (vocab:lifecycle:draft)
MERGE (n:Concept {id: 'vocab:lifecycle:draft'})
ON CREATE SET n += {"canonical_label": "Draft / Under Development", "definition": "Work in progress, subject to breaking alterations", "domain": "lifecycle_status", "id": "vocab:lifecycle:draft", "name": "draft"}
ON MATCH SET n += {"canonical_label": "Draft / Under Development", "definition": "Work in progress, subject to breaking alterations", "domain": "lifecycle_status", "id": "vocab:lifecycle:draft", "name": "draft"};

// Merge node Concept (vocab:security:internal)
MERGE (n:Concept {id: 'vocab:security:internal'})
ON CREATE SET n += {"canonical_label": "Internal Only", "definition": "Internal organizational data", "domain": "security_classification", "id": "vocab:security:internal", "name": "internal"}
ON MATCH SET n += {"canonical_label": "Internal Only", "definition": "Internal organizational data", "domain": "security_classification", "id": "vocab:security:internal", "name": "internal"};

// Merge node Concept (vocab:security:pii)
MERGE (n:Concept {id: 'vocab:security:pii'})
ON CREATE SET n += {"canonical_label": "Personally Identifiable Information", "definition": "Direct or indirect personal identifiable information", "domain": "security_classification", "id": "vocab:security:pii", "name": "pii"}
ON MATCH SET n += {"canonical_label": "Personally Identifiable Information", "definition": "Direct or indirect personal identifiable information", "domain": "security_classification", "id": "vocab:security:pii", "name": "pii"};

// Merge node Concept (vocab:security:public)
MERGE (n:Concept {id: 'vocab:security:public'})
ON CREATE SET n += {"canonical_label": "Public", "definition": "Data that may be freely disclosed", "domain": "security_classification", "id": "vocab:security:public", "name": "public"}
ON MATCH SET n += {"canonical_label": "Public", "definition": "Data that may be freely disclosed", "domain": "security_classification", "id": "vocab:security:public", "name": "public"};

// Merge node Database (urn:db:library_db)
MERGE (n:Database {id: 'urn:db:library_db'})
ON CREATE SET n += {"description": "Extracted from library_catalog.sql", "engine": "postgresql", "id": "urn:db:library_db", "name": "library_db"}
ON MATCH SET n += {"description": "Extracted from library_catalog.sql", "engine": "postgresql", "id": "urn:db:library_db", "name": "library_db"};

// Merge node Document (urn:doc:manual:standard_operating_procedure_txt)
MERGE (n:Document {id: 'urn:doc:manual:standard_operating_procedure_txt'})
ON CREATE SET n += {"doc_type": "technical_manual", "id": "urn:doc:manual:standard_operating_procedure_txt", "source_path": "standard_operating_procedure.txt", "title": "Inventory Reconciliation SOP", "version": "1.0.0"}
ON MATCH SET n += {"doc_type": "technical_manual", "id": "urn:doc:manual:standard_operating_procedure_txt", "source_path": "standard_operating_procedure.txt", "title": "Inventory Reconciliation SOP", "version": "1.0.0"};

// Merge node Document (urn:doc:wiki:architecture_wiki)
MERGE (n:Document {id: 'urn:doc:wiki:architecture_wiki'})
ON CREATE SET n += {"doc_type": "internal_wiki", "id": "urn:doc:wiki:architecture_wiki", "source_path": "architecture_wiki.md", "title": "Library Architecture Wiki", "version": "1.0"}
ON MATCH SET n += {"doc_type": "internal_wiki", "id": "urn:doc:wiki:architecture_wiki", "source_path": "architecture_wiki.md", "title": "Library Architecture Wiki", "version": "1.0"};

// Merge node Section (urn:doc:manual:standard_operating_procedure_txt:sec:1_0)
MERGE (n:Section {id: 'urn:doc:manual:standard_operating_procedure_txt:sec:1_0'})
ON CREATE SET n += {"content": "This procedure specifies the reconciliation guidelines for physical library circulation desks and digital ledgers.\nIt governs operations across table books and table loans.", "id": "urn:doc:manual:standard_operating_procedure_txt:sec:1_0", "level": 2, "title": "1.0 PURPOSE AND SCOPE"}
ON MATCH SET n += {"content": "This procedure specifies the reconciliation guidelines for physical library circulation desks and digital ledgers.\nIt governs operations across table books and table loans.", "id": "urn:doc:manual:standard_operating_procedure_txt:sec:1_0", "level": 2, "title": "1.0 PURPOSE AND SCOPE"};

// Merge node Section (urn:doc:manual:standard_operating_procedure_txt:sec:2_0)
MERGE (n:Section {id: 'urn:doc:manual:standard_operating_procedure_txt:sec:2_0'})
ON CREATE SET n += {"content": "At 18:00 UTC daily, the automated agent workflow queries service library_inventory_service.\nAny loan discrepancies detected between digital borrow records and shelf inventory are flagged for supervisor audit.", "id": "urn:doc:manual:standard_operating_procedure_txt:sec:2_0", "level": 2, "title": "2.0 DAILY RECONCILIATION ROUTINE"}
ON MATCH SET n += {"content": "At 18:00 UTC daily, the automated agent workflow queries service library_inventory_service.\nAny loan discrepancies detected between digital borrow records and shelf inventory are flagged for supervisor audit.", "id": "urn:doc:manual:standard_operating_procedure_txt:sec:2_0", "level": 2, "title": "2.0 DAILY RECONCILIATION ROUTINE"};

// Merge node Section (urn:doc:manual:standard_operating_procedure_txt:sec:3_0)
MERGE (n:Section {id: 'urn:doc:manual:standard_operating_procedure_txt:sec:3_0'})
ON CREATE SET n += {"content": "Loan records must comply with privacy and PII protection policies.\nPatron details stored in table patrons must not be retained past the statutory expiration limit.", "id": "urn:doc:manual:standard_operating_procedure_txt:sec:3_0", "level": 2, "title": "3.0 DATA GOVERNANCE AND RETENTION"}
ON MATCH SET n += {"content": "Loan records must comply with privacy and PII protection policies.\nPatron details stored in table patrons must not be retained past the statutory expiration limit.", "id": "urn:doc:manual:standard_operating_procedure_txt:sec:3_0", "level": 2, "title": "3.0 DATA GOVERNANCE AND RETENTION"};

// Merge node Section (urn:doc:wiki:architecture_wiki:sec:1)
MERGE (n:Section {id: 'urn:doc:wiki:architecture_wiki:sec:1'})
ON CREATE SET n += {"content": "", "id": "urn:doc:wiki:architecture_wiki:sec:1", "level": 1, "title": "Library Inventory Architecture & Domain Specification"}
ON MATCH SET n += {"content": "", "id": "urn:doc:wiki:architecture_wiki:sec:1", "level": 1, "title": "Library Inventory Architecture & Domain Specification"};

// Merge node Section (urn:doc:wiki:architecture_wiki:sec:2)
MERGE (n:Section {id: 'urn:doc:wiki:architecture_wiki:sec:2'})
ON CREATE SET n += {"content": "The Library Management platform unifies physical book circulation with autonomous agentic workflows.\nCore operations revolve around the service `library_inventory_service` and database tables `books`, `loans`, and `patrons`.", "id": "urn:doc:wiki:architecture_wiki:sec:2", "level": 2, "title": "System Overview"}
ON MATCH SET n += {"content": "The Library Management platform unifies physical book circulation with autonomous agentic workflows.\nCore operations revolve around the service `library_inventory_service` and database tables `books`, `loans`, and `patrons`.", "id": "urn:doc:wiki:architecture_wiki:sec:2", "level": 2, "title": "System Overview"};

// Merge node Section (urn:doc:wiki:architecture_wiki:sec:3)
MERGE (n:Section {id: 'urn:doc:wiki:architecture_wiki:sec:3'})
ON CREATE SET n += {"content": "When physical returns arrive at the circulation desk:\n1. The administrator or agent inspects the current ledger state.\n2. The record in table `books` is transitioned from checked out to available.\n3. The corresponding record in table `loans` has its `returned_at` timestamp committed.", "id": "urn:doc:wiki:architecture_wiki:sec:3", "level": 2, "title": "Inbound Book Processing"}
ON MATCH SET n += {"content": "When physical returns arrive at the circulation desk:\n1. The administrator or agent inspects the current ledger state.\n2. The record in table `books` is transitioned from checked out to available.\n3. The corresponding record in table `loans` has its `returned_at` timestamp committed.", "id": "urn:doc:wiki:architecture_wiki:sec:3", "level": 2, "title": "Inbound Book Processing"};

// Merge node Section (urn:doc:wiki:architecture_wiki:sec:4)
MERGE (n:Section {id: 'urn:doc:wiki:architecture_wiki:sec:4'})
ON CREATE SET n += {"content": "When a patron checks out an item:\n1. Verify patron standing in table `patrons`.\n2. Confirm item availability in table `books`.\n3. Create a loan record in table `loans` with expected due date.", "id": "urn:doc:wiki:architecture_wiki:sec:4", "level": 2, "title": "Outbound Checkout Protocol"}
ON MATCH SET n += {"content": "When a patron checks out an item:\n1. Verify patron standing in table `patrons`.\n2. Confirm item availability in table `books`.\n3. Create a loan record in table `loans` with expected due date.", "id": "urn:doc:wiki:architecture_wiki:sec:4", "level": 2, "title": "Outbound Checkout Protocol"};

// Merge node Service (urn:service:library_inventory_service)
MERGE (n:Service {id: 'urn:service:library_inventory_service'})
ON CREATE SET n += {"description": "Microservice for managing books, checkout operations, and loan returns", "id": "urn:service:library_inventory_service", "name": "library_inventory_service", "version": "1.2.0"}
ON MATCH SET n += {"description": "Microservice for managing books, checkout operations, and loan returns", "id": "urn:service:library_inventory_service", "name": "library_inventory_service", "version": "1.2.0"};

// Merge node Table (urn:db:library_db:table:books)
MERGE (n:Table {id: 'urn:db:library_db:table:books'})
ON CREATE SET n += {"description": "Relational table books", "id": "urn:db:library_db:table:books", "is_view": false, "name": "books", "schema_name": "public"}
ON MATCH SET n += {"description": "Relational table books", "id": "urn:db:library_db:table:books", "is_view": false, "name": "books", "schema_name": "public"};

// Merge node Table (urn:db:library_db:table:loans)
MERGE (n:Table {id: 'urn:db:library_db:table:loans'})
ON CREATE SET n += {"description": "Relational table loans", "id": "urn:db:library_db:table:loans", "is_view": false, "name": "loans", "schema_name": "public"}
ON MATCH SET n += {"description": "Relational table loans", "id": "urn:db:library_db:table:loans", "is_view": false, "name": "loans", "schema_name": "public"};

// Merge node Table (urn:db:library_db:table:patrons)
MERGE (n:Table {id: 'urn:db:library_db:table:patrons'})
ON CREATE SET n += {"description": "Relational table patrons", "id": "urn:db:library_db:table:patrons", "is_view": false, "name": "patrons", "schema_name": "public"}
ON MATCH SET n += {"description": "Relational table patrons", "id": "urn:db:library_db:table:patrons", "is_view": false, "name": "patrons", "schema_name": "public"};

// Merge edge (Concept)-[NARROWER_THAN]->(Concept)
MATCH (s:Concept {id: 'tax:asset:interface'})
MATCH (t:Concept {id: 'tax:asset:root'})
MERGE (s)-[r:NARROWER_THAN]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Concept)-[NARROWER_THAN]->(Concept)
MATCH (s:Concept {id: 'tax:asset:interface:api'})
MATCH (t:Concept {id: 'tax:asset:interface'})
MERGE (s)-[r:NARROWER_THAN]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Concept)-[NARROWER_THAN]->(Concept)
MATCH (s:Concept {id: 'tax:asset:interface:endpoint'})
MATCH (t:Concept {id: 'tax:asset:interface:api'})
MERGE (s)-[r:NARROWER_THAN]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Concept)-[NARROWER_THAN]->(Concept)
MATCH (s:Concept {id: 'tax:asset:knowledge'})
MATCH (t:Concept {id: 'tax:asset:root'})
MERGE (s)-[r:NARROWER_THAN]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Concept)-[NARROWER_THAN]->(Concept)
MATCH (s:Concept {id: 'tax:asset:knowledge:manual'})
MATCH (t:Concept {id: 'tax:asset:knowledge'})
MERGE (s)-[r:NARROWER_THAN]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Concept)-[NARROWER_THAN]->(Concept)
MATCH (s:Concept {id: 'tax:asset:knowledge:section'})
MATCH (t:Concept {id: 'tax:asset:knowledge'})
MERGE (s)-[r:NARROWER_THAN]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Concept)-[NARROWER_THAN]->(Concept)
MATCH (s:Concept {id: 'tax:asset:knowledge:wiki'})
MATCH (t:Concept {id: 'tax:asset:knowledge'})
MERGE (s)-[r:NARROWER_THAN]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Concept)-[NARROWER_THAN]->(Concept)
MATCH (s:Concept {id: 'tax:asset:structured'})
MATCH (t:Concept {id: 'tax:asset:root'})
MERGE (s)-[r:NARROWER_THAN]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Concept)-[NARROWER_THAN]->(Concept)
MATCH (s:Concept {id: 'tax:asset:structured:column'})
MATCH (t:Concept {id: 'tax:asset:structured:table'})
MERGE (s)-[r:NARROWER_THAN]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Concept)-[NARROWER_THAN]->(Concept)
MATCH (s:Concept {id: 'tax:asset:structured:database'})
MATCH (t:Concept {id: 'tax:asset:structured'})
MERGE (s)-[r:NARROWER_THAN]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Concept)-[NARROWER_THAN]->(Concept)
MATCH (s:Concept {id: 'tax:asset:structured:table'})
MATCH (t:Concept {id: 'tax:asset:structured:database'})
MERGE (s)-[r:NARROWER_THAN]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Database)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Database {id: 'urn:db:library_db'})
MATCH (t:Concept {id: 'tax:asset:structured:database'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Database)-[CONTAINS_TABLE]->(Table)
MATCH (s:Database {id: 'urn:db:library_db'})
MATCH (t:Table {id: 'urn:db:library_db:table:books'})
MERGE (s)-[r:CONTAINS_TABLE]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Database)-[CONTAINS_TABLE]->(Table)
MATCH (s:Database {id: 'urn:db:library_db'})
MATCH (t:Table {id: 'urn:db:library_db:table:loans'})
MERGE (s)-[r:CONTAINS_TABLE]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Database)-[CONTAINS_TABLE]->(Table)
MATCH (s:Database {id: 'urn:db:library_db'})
MATCH (t:Table {id: 'urn:db:library_db:table:patrons'})
MERGE (s)-[r:CONTAINS_TABLE]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Table)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Table {id: 'urn:db:library_db:table:books'})
MATCH (t:Concept {id: 'tax:asset:structured:table'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Table)-[HAS_COLUMN]->(Column)
MATCH (s:Table {id: 'urn:db:library_db:table:books'})
MATCH (t:Column {id: 'urn:db:library_db:table:books:col:author'})
MERGE (s)-[r:HAS_COLUMN]->(t)
ON CREATE SET r += {"ordinal_position": 4}
ON MATCH SET r += {"ordinal_position": 4};

// Merge edge (Table)-[HAS_COLUMN]->(Column)
MATCH (s:Table {id: 'urn:db:library_db:table:books'})
MATCH (t:Column {id: 'urn:db:library_db:table:books:col:created_at'})
MERGE (s)-[r:HAS_COLUMN]->(t)
ON CREATE SET r += {"ordinal_position": 7}
ON MATCH SET r += {"ordinal_position": 7};

// Merge edge (Table)-[HAS_COLUMN]->(Column)
MATCH (s:Table {id: 'urn:db:library_db:table:books'})
MATCH (t:Column {id: 'urn:db:library_db:table:books:col:id'})
MERGE (s)-[r:HAS_COLUMN]->(t)
ON CREATE SET r += {"ordinal_position": 1}
ON MATCH SET r += {"ordinal_position": 1};

// Merge edge (Table)-[HAS_COLUMN]->(Column)
MATCH (s:Table {id: 'urn:db:library_db:table:books'})
MATCH (t:Column {id: 'urn:db:library_db:table:books:col:isbn'})
MERGE (s)-[r:HAS_COLUMN]->(t)
ON CREATE SET r += {"ordinal_position": 2}
ON MATCH SET r += {"ordinal_position": 2};

// Merge edge (Table)-[HAS_COLUMN]->(Column)
MATCH (s:Table {id: 'urn:db:library_db:table:books'})
MATCH (t:Column {id: 'urn:db:library_db:table:books:col:publication_year'})
MERGE (s)-[r:HAS_COLUMN]->(t)
ON CREATE SET r += {"ordinal_position": 5}
ON MATCH SET r += {"ordinal_position": 5};

// Merge edge (Table)-[HAS_COLUMN]->(Column)
MATCH (s:Table {id: 'urn:db:library_db:table:books'})
MATCH (t:Column {id: 'urn:db:library_db:table:books:col:status'})
MERGE (s)-[r:HAS_COLUMN]->(t)
ON CREATE SET r += {"ordinal_position": 6}
ON MATCH SET r += {"ordinal_position": 6};

// Merge edge (Table)-[HAS_COLUMN]->(Column)
MATCH (s:Table {id: 'urn:db:library_db:table:books'})
MATCH (t:Column {id: 'urn:db:library_db:table:books:col:title'})
MERGE (s)-[r:HAS_COLUMN]->(t)
ON CREATE SET r += {"ordinal_position": 3}
ON MATCH SET r += {"ordinal_position": 3};

// Merge edge (Column)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Column {id: 'urn:db:library_db:table:books:col:author'})
MATCH (t:Concept {id: 'tax:asset:structured:column'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Column)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Column {id: 'urn:db:library_db:table:books:col:created_at'})
MATCH (t:Concept {id: 'tax:asset:structured:column'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Column)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Column {id: 'urn:db:library_db:table:books:col:created_at'})
MATCH (t:Concept {id: 'vocab:data_type:timestamp'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Column)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Column {id: 'urn:db:library_db:table:books:col:id'})
MATCH (t:Concept {id: 'tax:asset:structured:column'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Column)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Column {id: 'urn:db:library_db:table:books:col:isbn'})
MATCH (t:Concept {id: 'tax:asset:structured:column'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Column)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Column {id: 'urn:db:library_db:table:books:col:publication_year'})
MATCH (t:Concept {id: 'tax:asset:structured:column'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Column)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Column {id: 'urn:db:library_db:table:books:col:publication_year'})
MATCH (t:Concept {id: 'vocab:data_type:integer'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Column)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Column {id: 'urn:db:library_db:table:books:col:status'})
MATCH (t:Concept {id: 'tax:asset:structured:column'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Column)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Column {id: 'urn:db:library_db:table:books:col:title'})
MATCH (t:Concept {id: 'tax:asset:structured:column'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Table)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Table {id: 'urn:db:library_db:table:loans'})
MATCH (t:Concept {id: 'tax:asset:structured:table'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Table)-[HAS_COLUMN]->(Column)
MATCH (s:Table {id: 'urn:db:library_db:table:loans'})
MATCH (t:Column {id: 'urn:db:library_db:table:loans:col:book_id'})
MERGE (s)-[r:HAS_COLUMN]->(t)
ON CREATE SET r += {"ordinal_position": 2}
ON MATCH SET r += {"ordinal_position": 2};

// Merge edge (Table)-[HAS_COLUMN]->(Column)
MATCH (s:Table {id: 'urn:db:library_db:table:loans'})
MATCH (t:Column {id: 'urn:db:library_db:table:loans:col:borrowed_at'})
MERGE (s)-[r:HAS_COLUMN]->(t)
ON CREATE SET r += {"ordinal_position": 4}
ON MATCH SET r += {"ordinal_position": 4};

// Merge edge (Table)-[HAS_COLUMN]->(Column)
MATCH (s:Table {id: 'urn:db:library_db:table:loans'})
MATCH (t:Column {id: 'urn:db:library_db:table:loans:col:due_date'})
MERGE (s)-[r:HAS_COLUMN]->(t)
ON CREATE SET r += {"ordinal_position": 5}
ON MATCH SET r += {"ordinal_position": 5};

// Merge edge (Table)-[HAS_COLUMN]->(Column)
MATCH (s:Table {id: 'urn:db:library_db:table:loans'})
MATCH (t:Column {id: 'urn:db:library_db:table:loans:col:id'})
MERGE (s)-[r:HAS_COLUMN]->(t)
ON CREATE SET r += {"ordinal_position": 1}
ON MATCH SET r += {"ordinal_position": 1};

// Merge edge (Table)-[HAS_COLUMN]->(Column)
MATCH (s:Table {id: 'urn:db:library_db:table:loans'})
MATCH (t:Column {id: 'urn:db:library_db:table:loans:col:patron_id'})
MERGE (s)-[r:HAS_COLUMN]->(t)
ON CREATE SET r += {"ordinal_position": 3}
ON MATCH SET r += {"ordinal_position": 3};

// Merge edge (Table)-[HAS_COLUMN]->(Column)
MATCH (s:Table {id: 'urn:db:library_db:table:loans'})
MATCH (t:Column {id: 'urn:db:library_db:table:loans:col:returned_at'})
MERGE (s)-[r:HAS_COLUMN]->(t)
ON CREATE SET r += {"ordinal_position": 6}
ON MATCH SET r += {"ordinal_position": 6};

// Merge edge (Column)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Column {id: 'urn:db:library_db:table:loans:col:book_id'})
MATCH (t:Concept {id: 'tax:asset:structured:column'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Column)-[REFERENCES_COLUMN]->(Column)
MATCH (s:Column {id: 'urn:db:library_db:table:loans:col:book_id'})
MATCH (t:Column {id: 'urn:db:library_db:table:books:col:id'})
MERGE (s)-[r:REFERENCES_COLUMN]->(t)
ON CREATE SET r += {"constraint_name": "fk_loans_book_id"}
ON MATCH SET r += {"constraint_name": "fk_loans_book_id"};

// Merge edge (Column)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Column {id: 'urn:db:library_db:table:loans:col:borrowed_at'})
MATCH (t:Concept {id: 'tax:asset:structured:column'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Column)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Column {id: 'urn:db:library_db:table:loans:col:borrowed_at'})
MATCH (t:Concept {id: 'vocab:data_type:timestamp'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Column)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Column {id: 'urn:db:library_db:table:loans:col:due_date'})
MATCH (t:Concept {id: 'tax:asset:structured:column'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Column)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Column {id: 'urn:db:library_db:table:loans:col:due_date'})
MATCH (t:Concept {id: 'vocab:data_type:timestamp'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Column)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Column {id: 'urn:db:library_db:table:loans:col:id'})
MATCH (t:Concept {id: 'tax:asset:structured:column'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Column)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Column {id: 'urn:db:library_db:table:loans:col:patron_id'})
MATCH (t:Concept {id: 'tax:asset:structured:column'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Column)-[REFERENCES_COLUMN]->(Column)
MATCH (s:Column {id: 'urn:db:library_db:table:loans:col:patron_id'})
MATCH (t:Column {id: 'urn:db:library_db:table:patrons:col:id'})
MERGE (s)-[r:REFERENCES_COLUMN]->(t)
ON CREATE SET r += {"constraint_name": "fk_loans_patron_id"}
ON MATCH SET r += {"constraint_name": "fk_loans_patron_id"};

// Merge edge (Column)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Column {id: 'urn:db:library_db:table:loans:col:returned_at'})
MATCH (t:Concept {id: 'tax:asset:structured:column'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Column)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Column {id: 'urn:db:library_db:table:loans:col:returned_at'})
MATCH (t:Concept {id: 'vocab:data_type:timestamp'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Table)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Table {id: 'urn:db:library_db:table:patrons'})
MATCH (t:Concept {id: 'tax:asset:structured:table'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Table)-[HAS_COLUMN]->(Column)
MATCH (s:Table {id: 'urn:db:library_db:table:patrons'})
MATCH (t:Column {id: 'urn:db:library_db:table:patrons:col:email'})
MERGE (s)-[r:HAS_COLUMN]->(t)
ON CREATE SET r += {"ordinal_position": 3}
ON MATCH SET r += {"ordinal_position": 3};

// Merge edge (Table)-[HAS_COLUMN]->(Column)
MATCH (s:Table {id: 'urn:db:library_db:table:patrons'})
MATCH (t:Column {id: 'urn:db:library_db:table:patrons:col:full_name'})
MERGE (s)-[r:HAS_COLUMN]->(t)
ON CREATE SET r += {"ordinal_position": 2}
ON MATCH SET r += {"ordinal_position": 2};

// Merge edge (Table)-[HAS_COLUMN]->(Column)
MATCH (s:Table {id: 'urn:db:library_db:table:patrons'})
MATCH (t:Column {id: 'urn:db:library_db:table:patrons:col:id'})
MERGE (s)-[r:HAS_COLUMN]->(t)
ON CREATE SET r += {"ordinal_position": 1}
ON MATCH SET r += {"ordinal_position": 1};

// Merge edge (Table)-[HAS_COLUMN]->(Column)
MATCH (s:Table {id: 'urn:db:library_db:table:patrons'})
MATCH (t:Column {id: 'urn:db:library_db:table:patrons:col:membership_tier'})
MERGE (s)-[r:HAS_COLUMN]->(t)
ON CREATE SET r += {"ordinal_position": 4}
ON MATCH SET r += {"ordinal_position": 4};

// Merge edge (Column)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Column {id: 'urn:db:library_db:table:patrons:col:email'})
MATCH (t:Concept {id: 'tax:asset:structured:column'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Column)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Column {id: 'urn:db:library_db:table:patrons:col:full_name'})
MATCH (t:Concept {id: 'tax:asset:structured:column'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Column)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Column {id: 'urn:db:library_db:table:patrons:col:id'})
MATCH (t:Concept {id: 'tax:asset:structured:column'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Column)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Column {id: 'urn:db:library_db:table:patrons:col:membership_tier'})
MATCH (t:Concept {id: 'tax:asset:structured:column'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Document)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Document {id: 'urn:doc:manual:standard_operating_procedure_txt'})
MATCH (t:Concept {id: 'tax:asset:knowledge:manual'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Document)-[HAS_SECTION]->(Section)
MATCH (s:Document {id: 'urn:doc:manual:standard_operating_procedure_txt'})
MATCH (t:Section {id: 'urn:doc:manual:standard_operating_procedure_txt:sec:1_0'})
MERGE (s)-[r:HAS_SECTION]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Document)-[HAS_SECTION]->(Section)
MATCH (s:Document {id: 'urn:doc:manual:standard_operating_procedure_txt'})
MATCH (t:Section {id: 'urn:doc:manual:standard_operating_procedure_txt:sec:2_0'})
MERGE (s)-[r:HAS_SECTION]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Document)-[HAS_SECTION]->(Section)
MATCH (s:Document {id: 'urn:doc:manual:standard_operating_procedure_txt'})
MATCH (t:Section {id: 'urn:doc:manual:standard_operating_procedure_txt:sec:3_0'})
MERGE (s)-[r:HAS_SECTION]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Section)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Section {id: 'urn:doc:manual:standard_operating_procedure_txt:sec:1_0'})
MATCH (t:Concept {id: 'tax:asset:knowledge:section'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Section)-[DOCUMENTS_ENTITY]->(Table)
MATCH (s:Section {id: 'urn:doc:manual:standard_operating_procedure_txt:sec:1_0'})
MATCH (t:Table {id: 'urn:db:main_db:table:books'})
MERGE (s)-[r:DOCUMENTS_ENTITY]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Section)-[DOCUMENTS_ENTITY]->(Table)
MATCH (s:Section {id: 'urn:doc:manual:standard_operating_procedure_txt:sec:1_0'})
MATCH (t:Table {id: 'urn:db:main_db:table:loans'})
MERGE (s)-[r:DOCUMENTS_ENTITY]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Section)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Section {id: 'urn:doc:manual:standard_operating_procedure_txt:sec:2_0'})
MATCH (t:Concept {id: 'tax:asset:knowledge:section'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Section)-[DOCUMENTS_ENTITY]->(Service)
MATCH (s:Section {id: 'urn:doc:manual:standard_operating_procedure_txt:sec:2_0'})
MATCH (t:Service {id: 'urn:service:library_inventory_service'})
MERGE (s)-[r:DOCUMENTS_ENTITY]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Section)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Section {id: 'urn:doc:manual:standard_operating_procedure_txt:sec:3_0'})
MATCH (t:Concept {id: 'tax:asset:knowledge:section'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Section)-[DOCUMENTS_ENTITY]->(Table)
MATCH (s:Section {id: 'urn:doc:manual:standard_operating_procedure_txt:sec:3_0'})
MATCH (t:Table {id: 'urn:db:main_db:table:patrons'})
MERGE (s)-[r:DOCUMENTS_ENTITY]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Document)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Document {id: 'urn:doc:wiki:architecture_wiki'})
MATCH (t:Concept {id: 'tax:asset:knowledge:wiki'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Document)-[DOCUMENTS_ENTITY]->(Table)
MATCH (s:Document {id: 'urn:doc:wiki:architecture_wiki'})
MATCH (t:Table {id: 'urn:db:main_db:table:books'})
MERGE (s)-[r:DOCUMENTS_ENTITY]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Document)-[DOCUMENTS_ENTITY]->(Table)
MATCH (s:Document {id: 'urn:doc:wiki:architecture_wiki'})
MATCH (t:Table {id: 'urn:db:main_db:table:loans'})
MERGE (s)-[r:DOCUMENTS_ENTITY]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Document)-[DOCUMENTS_ENTITY]->(Table)
MATCH (s:Document {id: 'urn:doc:wiki:architecture_wiki'})
MATCH (t:Table {id: 'urn:db:main_db:table:patrons'})
MERGE (s)-[r:DOCUMENTS_ENTITY]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Document)-[DOCUMENTS_ENTITY]->(Table)
MATCH (s:Document {id: 'urn:doc:wiki:architecture_wiki'})
MATCH (t:Table {id: 'urn:db:main_db:table:s'})
MERGE (s)-[r:DOCUMENTS_ENTITY]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Document)-[DOCUMENTS_ENTITY]->(Service)
MATCH (s:Document {id: 'urn:doc:wiki:architecture_wiki'})
MATCH (t:Service {id: 'urn:service:library_inventory_service'})
MERGE (s)-[r:DOCUMENTS_ENTITY]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Document)-[HAS_SECTION]->(Section)
MATCH (s:Document {id: 'urn:doc:wiki:architecture_wiki'})
MATCH (t:Section {id: 'urn:doc:wiki:architecture_wiki:sec:1'})
MERGE (s)-[r:HAS_SECTION]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Document)-[HAS_SECTION]->(Section)
MATCH (s:Document {id: 'urn:doc:wiki:architecture_wiki'})
MATCH (t:Section {id: 'urn:doc:wiki:architecture_wiki:sec:2'})
MERGE (s)-[r:HAS_SECTION]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Document)-[HAS_SECTION]->(Section)
MATCH (s:Document {id: 'urn:doc:wiki:architecture_wiki'})
MATCH (t:Section {id: 'urn:doc:wiki:architecture_wiki:sec:3'})
MERGE (s)-[r:HAS_SECTION]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Document)-[HAS_SECTION]->(Section)
MATCH (s:Document {id: 'urn:doc:wiki:architecture_wiki'})
MATCH (t:Section {id: 'urn:doc:wiki:architecture_wiki:sec:4'})
MERGE (s)-[r:HAS_SECTION]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Section)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Section {id: 'urn:doc:wiki:architecture_wiki:sec:1'})
MATCH (t:Concept {id: 'tax:asset:knowledge:section'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Section)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Section {id: 'urn:doc:wiki:architecture_wiki:sec:2'})
MATCH (t:Concept {id: 'tax:asset:knowledge:section'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Section)-[DOCUMENTS_ENTITY]->(Table)
MATCH (s:Section {id: 'urn:doc:wiki:architecture_wiki:sec:2'})
MATCH (t:Table {id: 'urn:db:main_db:table:s'})
MERGE (s)-[r:DOCUMENTS_ENTITY]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Section)-[DOCUMENTS_ENTITY]->(Service)
MATCH (s:Section {id: 'urn:doc:wiki:architecture_wiki:sec:2'})
MATCH (t:Service {id: 'urn:service:library_inventory_service'})
MERGE (s)-[r:DOCUMENTS_ENTITY]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Section)-[SUBSECTION_OF]->(Section)
MATCH (s:Section {id: 'urn:doc:wiki:architecture_wiki:sec:2'})
MATCH (t:Section {id: 'urn:doc:wiki:architecture_wiki:sec:1'})
MERGE (s)-[r:SUBSECTION_OF]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Section)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Section {id: 'urn:doc:wiki:architecture_wiki:sec:3'})
MATCH (t:Concept {id: 'tax:asset:knowledge:section'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Section)-[DOCUMENTS_ENTITY]->(Table)
MATCH (s:Section {id: 'urn:doc:wiki:architecture_wiki:sec:3'})
MATCH (t:Table {id: 'urn:db:main_db:table:books'})
MERGE (s)-[r:DOCUMENTS_ENTITY]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Section)-[DOCUMENTS_ENTITY]->(Table)
MATCH (s:Section {id: 'urn:doc:wiki:architecture_wiki:sec:3'})
MATCH (t:Table {id: 'urn:db:main_db:table:loans'})
MERGE (s)-[r:DOCUMENTS_ENTITY]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Section)-[SUBSECTION_OF]->(Section)
MATCH (s:Section {id: 'urn:doc:wiki:architecture_wiki:sec:3'})
MATCH (t:Section {id: 'urn:doc:wiki:architecture_wiki:sec:1'})
MERGE (s)-[r:SUBSECTION_OF]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Section)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Section {id: 'urn:doc:wiki:architecture_wiki:sec:4'})
MATCH (t:Concept {id: 'tax:asset:knowledge:section'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Section)-[DOCUMENTS_ENTITY]->(Table)
MATCH (s:Section {id: 'urn:doc:wiki:architecture_wiki:sec:4'})
MATCH (t:Table {id: 'urn:db:main_db:table:books'})
MERGE (s)-[r:DOCUMENTS_ENTITY]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Section)-[DOCUMENTS_ENTITY]->(Table)
MATCH (s:Section {id: 'urn:doc:wiki:architecture_wiki:sec:4'})
MATCH (t:Table {id: 'urn:db:main_db:table:loans'})
MERGE (s)-[r:DOCUMENTS_ENTITY]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Section)-[DOCUMENTS_ENTITY]->(Table)
MATCH (s:Section {id: 'urn:doc:wiki:architecture_wiki:sec:4'})
MATCH (t:Table {id: 'urn:db:main_db:table:patrons'})
MERGE (s)-[r:DOCUMENTS_ENTITY]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Section)-[SUBSECTION_OF]->(Section)
MATCH (s:Section {id: 'urn:doc:wiki:architecture_wiki:sec:4'})
MATCH (t:Section {id: 'urn:doc:wiki:architecture_wiki:sec:1'})
MERGE (s)-[r:SUBSECTION_OF]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Service)-[CLASSIFIED_AS]->(Concept)
MATCH (s:Service {id: 'urn:service:library_inventory_service'})
MATCH (t:Concept {id: 'tax:asset:interface:api'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Service)-[EXPOSES_ENDPOINT]->(ApiEndpoint)
MATCH (s:Service {id: 'urn:service:library_inventory_service'})
MATCH (t:ApiEndpoint {id: 'urn:service:library_inventory_service:endpoint:GET:api/v1/books'})
MERGE (s)-[r:EXPOSES_ENDPOINT]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Service)-[EXPOSES_ENDPOINT]->(ApiEndpoint)
MATCH (s:Service {id: 'urn:service:library_inventory_service'})
MATCH (t:ApiEndpoint {id: 'urn:service:library_inventory_service:endpoint:GET:api/v1/patrons'})
MERGE (s)-[r:EXPOSES_ENDPOINT]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Service)-[EXPOSES_ENDPOINT]->(ApiEndpoint)
MATCH (s:Service {id: 'urn:service:library_inventory_service'})
MATCH (t:ApiEndpoint {id: 'urn:service:library_inventory_service:endpoint:POST:api/v1/books'})
MERGE (s)-[r:EXPOSES_ENDPOINT]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (Service)-[EXPOSES_ENDPOINT]->(ApiEndpoint)
MATCH (s:Service {id: 'urn:service:library_inventory_service'})
MATCH (t:ApiEndpoint {id: 'urn:service:library_inventory_service:endpoint:POST:api/v1/loans'})
MERGE (s)-[r:EXPOSES_ENDPOINT]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (ApiEndpoint)-[ACCESSES_TABLE]->(Table)
MATCH (s:ApiEndpoint {id: 'urn:service:library_inventory_service:endpoint:GET:api/v1/books'})
MATCH (t:Table {id: 'urn:db:main_db:table:books'})
MERGE (s)-[r:ACCESSES_TABLE]->(t)
ON CREATE SET r += {"operation": "READ"}
ON MATCH SET r += {"operation": "READ"};

// Merge edge (ApiEndpoint)-[CLASSIFIED_AS]->(Concept)
MATCH (s:ApiEndpoint {id: 'urn:service:library_inventory_service:endpoint:GET:api/v1/books'})
MATCH (t:Concept {id: 'tax:asset:interface:endpoint'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (ApiEndpoint)-[ACCESSES_TABLE]->(Table)
MATCH (s:ApiEndpoint {id: 'urn:service:library_inventory_service:endpoint:GET:api/v1/patrons'})
MATCH (t:Table {id: 'urn:db:main_db:table:patrons'})
MERGE (s)-[r:ACCESSES_TABLE]->(t)
ON CREATE SET r += {"operation": "READ"}
ON MATCH SET r += {"operation": "READ"};

// Merge edge (ApiEndpoint)-[CLASSIFIED_AS]->(Concept)
MATCH (s:ApiEndpoint {id: 'urn:service:library_inventory_service:endpoint:GET:api/v1/patrons'})
MATCH (t:Concept {id: 'tax:asset:interface:endpoint'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (ApiEndpoint)-[ACCESSES_TABLE]->(Table)
MATCH (s:ApiEndpoint {id: 'urn:service:library_inventory_service:endpoint:POST:api/v1/books'})
MATCH (t:Table {id: 'urn:db:main_db:table:books'})
MERGE (s)-[r:ACCESSES_TABLE]->(t)
ON CREATE SET r += {"operation": "WRITE"}
ON MATCH SET r += {"operation": "WRITE"};

// Merge edge (ApiEndpoint)-[CLASSIFIED_AS]->(Concept)
MATCH (s:ApiEndpoint {id: 'urn:service:library_inventory_service:endpoint:POST:api/v1/books'})
MATCH (t:Concept {id: 'tax:asset:interface:endpoint'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};

// Merge edge (ApiEndpoint)-[ACCESSES_TABLE]->(Table)
MATCH (s:ApiEndpoint {id: 'urn:service:library_inventory_service:endpoint:POST:api/v1/loans'})
MATCH (t:Table {id: 'urn:db:main_db:table:loans'})
MERGE (s)-[r:ACCESSES_TABLE]->(t)
ON CREATE SET r += {"operation": "WRITE"}
ON MATCH SET r += {"operation": "WRITE"};

// Merge edge (ApiEndpoint)-[CLASSIFIED_AS]->(Concept)
MATCH (s:ApiEndpoint {id: 'urn:service:library_inventory_service:endpoint:POST:api/v1/loans'})
MATCH (t:Concept {id: 'tax:asset:interface:endpoint'})
MERGE (s)-[r:CLASSIFIED_AS]->(t)
ON CREATE SET r += {}
ON MATCH SET r += {};
