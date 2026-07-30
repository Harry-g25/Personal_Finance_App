# Project Requirements

Written By: Harry Gomm | Last Updated: 30/07/2026

---

## 1. MVP Scope

The MVP will focus on importing bank transaction data from CSV files, storing transactions locally, categorising spending, and displaying basic summaries.

---

## 2. Functional Requirements

### CSV Import
- The user must be able to upload a CSV file containing bank transactions.
- The system must read transaction dates, descriptions, amounts, and account information.
- The system should allow the user to confirm or adjust imported data before saving.

### Transaction Tracking
- The system must store transactions in a SQLite database.
- The user must be able to view imported transactions.
- The user should be able to edit transaction categories.

### Categories
- The user must be able to assign categories to transactions.
- The system should provide default categories such as groceries, bills, transport, income, savings, and entertainment.

### Basic Summaries
- The system must show total income.
- The system must show total spending.
- The system must show spending grouped by category.

---

## 3. Non-Functional Requirements

- Data should be stored locally.
- The application should be simple to use for everyday finance tracking.
- The database should be structured so future reporting and forecasting features can be added.