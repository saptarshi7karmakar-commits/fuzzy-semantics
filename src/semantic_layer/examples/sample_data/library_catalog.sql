-- =============================================================================
-- Relational Database Schema: Library Management & Book Inventory
-- =============================================================================

CREATE TABLE books (
    id VARCHAR(64) PRIMARY KEY,
    isbn VARCHAR(32) NOT NULL,
    title VARCHAR(255) NOT NULL,
    author VARCHAR(255) NOT NULL,
    publication_year INT,
    status VARCHAR(32) NOT NULL DEFAULT 'available',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE patrons (
    id VARCHAR(64) PRIMARY KEY,
    full_name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    membership_tier VARCHAR(32) DEFAULT 'standard'
);

CREATE TABLE loans (
    id VARCHAR(64) PRIMARY KEY,
    book_id VARCHAR(64) NOT NULL REFERENCES books(id),
    patron_id VARCHAR(64) NOT NULL REFERENCES patrons(id),
    borrowed_at TIMESTAMP NOT NULL,
    due_date TIMESTAMP NOT NULL,
    returned_at TIMESTAMP
);
