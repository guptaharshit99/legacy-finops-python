# Legacy Python FinOps System

This repository contains a simulated **legacy Financial Operations (FinOps)** application written in plain Python.

The project is intentionally designed to look and feel like an old internal finance system that has grown over time without strong engineering practices. It is useful for demonstrations around:

- Legacy code understanding
- Refactoring
- Test-driven development
- Code modernization
- AI-assisted code review
- Technical debt analysis
- Moving from script-style code to maintainable architecture

## What the system does

The application performs simple financial operations across multiple business units and projects.

It includes modules for:

1. **Budgeting**
   - Reads budget limits by department and category
   - Compares actual spend against budget
   - Produces basic budget variance output

2. **Expense Tracking**
   - Reads employee and department expense records
   - Summarizes expenses by department, category, project, and vendor
   - Flags suspicious or high expenses using hardcoded rules

3. **Invoice Processing**
   - Reads vendor invoices
   - Calculates taxes and late fees
   - Marks invoices as paid, unpaid, overdue, or disputed
   - Produces invoice summaries

4. **Cost Allocation**
   - Allocates shared costs across departments and projects
   - Uses basic percentage-based allocation rules from JSON files

5. **Financial Reporting**
   - Generates an overall management-style report
   - Combines budget, expense, invoice, and allocation data

## Why the code looks bad

This project intentionally contains legacy code smells, including:

- Long functions
- Duplicated logic
- Poor variable names
- Global variables
- Magic numbers
- No type hints
- Weak naming conventions
- Minimal validation
- Almost no error handling
- Mixed business logic and presentation logic
- Hardcoded file paths and hardcoded finance rules
- Repeated CSV parsing logic
- Inconsistent return structures

This is intentional. The goal is to provide realistic code that can be refactored.

## Requirements

Python 3.9 or higher is recommended.

No external packages are required.

The project uses only the Python standard library.

## How to run

From the project root:

```bash
python main.py
```

The application will:

1. Load sample CSV and JSON data
2. Run budgeting checks
3. Analyze expenses
4. Process invoices
5. Allocate shared costs
6. Generate a financial summary report
7. Write a text report to the `output/` folder

## Project structure

```text
legacy-finops-python/
├── README.md
├── main.py
├── config/
│   ├── app_config.json
│   └── budget_rules.json
├── data/
│   ├── cost_centers.json
│   ├── departments.csv
│   ├── expenses.csv
│   ├── invoices.csv
│   └── projects.json
├── legacyfin/
│   ├── __init__.py
│   ├── budgeting.py
│   ├── cost_allocation.py
│   ├── data_loader.py
│   ├── expense_tracking.py
│   ├── financial_reporting.py
│   ├── globals.py
│   ├── invoice_processing.py
│   └── legacy_utils.py
└── output/
    └── .gitkeep
```

## Suggested refactoring exercises

You can use this project to practice:

- Adding unit tests before changing behavior
- Replacing global variables with configuration objects
- Adding type hints
- Breaking long functions into smaller functions
- Replacing dictionaries with dataclasses
- Separating IO from business logic
- Creating service classes
- Centralizing CSV and JSON loading
- Improving validation and error handling
- Replacing print statements with logging
- Making financial rules configurable
- Adding command-line arguments

## Example modernization path

A suggested refactoring order:

1. Add tests for current behavior
2. Create a dedicated data access layer
3. Move hardcoded rules into configuration
4. Split long report generation functions
5. Normalize return values
6. Add type hints
7. Introduce dataclasses for Expense, Invoice, Department, and Project
8. Add logging
9. Add CLI arguments
10. Add proper error handling

## Important note

This is not production finance software. It is a teaching and demonstration project.
