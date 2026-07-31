# Software Architecture

Written By: Harry Gomm | Last Updated: 30/07/2026

---

## 1. Purpose

This document describes the software architecture for the Personal Finance App MVP.

The MVP focuses on importing CSV bank transaction data, storing it locally in SQLite, categorising transactions, and displaying basic financial summaries.

---

## 2. Architecture Overview

The application will use a layered architecture. Each layer has a clear responsibility so the application remains easy to understand, test, and extend.

- UI Layer
- Service Layer
- Repository Layer
- Database Layer
- Integration Layer

---

## 3. Application Layers

### UI Layer

The UI layer is responsible for displaying the application interface and handling user interactions.

This includes:

- Pages
- Navigation
- Forms
- Tables
- Charts
- Summary cards

Examples in the current project structure:

- `src/app/ui/app.py`
- `src/app/ui/navigation.py`
- `src/app/ui/pages/`
- `src/app/ui/components/`
- `src/app/ui/charts/`

### Service Layer

The service layer is responsible for business logic and coordination between the UI, repositories, and integrations.

This includes:

- Validating imported transactions
- Coordinating CSV imports
- Calculating financial summaries
- Applying category logic
- Preparing data for reports and charts

Examples in the current project structure:

- `src/app/services/transaction_service.py`
- `src/app/services/account_service.py`
- `src/app/services/budget_service.py`
- `src/app/services/report_service.py`
- `src/app/services/forecast_service.py`

### Repository Layer

The repository layer is responsible for reading from and writing to the database.

Repositories should hide database details from the service layer. This means the rest of the application should not need to know the exact SQL used to store or retrieve data.

Examples in the current project structure:

- `src/app/repositories/transaction_repository.py`
- `src/app/repositories/account_repository.py`
- `src/app/repositories/budget_repository.py`

### Database Layer

The database layer is responsible for SQLite connection management and schema setup.

This includes:

- Creating database connections
- Defining tables
- Managing schema creation
- Supporting future database migrations

Examples in the current project structure:

- `src/app/database/connection.py`
- `src/app/database/schema.py`

### Integration Layer

The integration layer is responsible for importing data from external sources.

For the MVP, the main integration is CSV import. Open Banking is a future feature and should not be required for the initial version.

Examples in the current project structure:

- `src/app/integrations/csv/`
- `src/app/integrations/open_banking/`

---

## 4. Data Flow

### CSV Import Flow

1. The user uploads a CSV bank statement.
2. The CSV integration reads the file.
3. The system maps CSV columns to transaction fields.
4. The service layer validates and prepares the transactions.
5. The repository layer saves the transactions to SQLite.
6. The UI displays the imported transactions.
7. The user can review, edit, delete, or categorise transactions.
8. The application displays basic summaries.

---

## 5. Core Data Concepts

The MVP will likely need the following core data concepts:

- Account
- Transaction
- Category
- Budget
- Savings Goal

The first version should prioritise accounts, transactions, and categories. Budgets and savings goals can be introduced after the core transaction workflow is stable.

---

## 6. Key Design Decisions

- SQLite will be used for local data storage.
- CSV import will be the first supported import method.
- Open Banking will be treated as a future feature.
- Financial data will remain local for the MVP.
- The application will use separate layers for UI, services, repositories, database access, and integrations.
- Forecasting and what-if analysis will be designed later, after core tracking and reporting are stable.

---

## 7. Non-Functional Considerations

### Privacy

The application should prioritise local data storage and user control. Sensitive financial data should not leave the user's machine during the MVP.

### Maintainability

The codebase should be organised so that new features can be added without rewriting existing functionality.

### Testability

Business logic should live in services where it can be tested without requiring the full UI.

### Extensibility

The architecture should allow future support for Open Banking, automated categorisation, advanced reporting, and forecasting.

---

## 8. Future Architecture Considerations

Future versions may require additional architecture decisions around:

- Open Banking providers
- Authentication and authorisation
- Database migrations
- Data encryption
- Automated transaction categorisation
- Forecasting models
- Multi-account reporting
- Backup and restore
- Cloud sync

These should not block the MVP unless they directly affect the Phase 1 design.
