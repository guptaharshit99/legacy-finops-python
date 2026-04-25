# Global paths and constants used everywhere.
# In a real refactoring, this should be replaced with dependency injection
# or a proper configuration object.

DATA_FOLDER = "data"
CONFIG_FOLDER = "config"

CONFIG_FILE = "config/app_config.json"
BUDGET_FILE = "config/budget_rules.json"

EXPENSE_FILE = "data/expenses.csv"
INVOICE_FILE = "data/invoices.csv"
DEPARTMENT_FILE = "data/departments.csv"
PROJECT_FILE = "data/projects.json"
COST_CENTER_FILE = "data/cost_centers.json"

REPORT_FILE = "output/financial_report.txt"

# Magic numbers and hardcoded business settings.
HIGH_SPEND = 1000
PANIC_SPEND = 5000
TAX = 0.08
LATE_FEE = 0.03
APPROVAL_LIMIT = 2500
DEFAULT_MONTHS = 4
