# Library Inventory Architecture & Domain Specification

## System Overview
The Library Management platform unifies physical book circulation with autonomous agentic workflows.
Core operations revolve around the service `library_inventory_service` and database tables `books`, `loans`, and `patrons`.

## Inbound Book Processing
When physical returns arrive at the circulation desk:
1. The administrator or agent inspects the current ledger state.
2. The record in table `books` is transitioned from checked out to available.
3. The corresponding record in table `loans` has its `returned_at` timestamp committed.

## Outbound Checkout Protocol
When a patron checks out an item:
1. Verify patron standing in table `patrons`.
2. Confirm item availability in table `books`.
3. Create a loan record in table `loans` with expected due date.
