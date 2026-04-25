from legacyfin import legacy_utils
from legacyfin import budgeting
from legacyfin import expense_tracking
from legacyfin import invoice_processing
from legacyfin import cost_allocation
from legacyfin import data_loader


def make_big_report(budget_rows, expense_summary, invoice_rows, allocation_rows):
    # A giant report function that does too much.
    # It creates a big text report by hand.
    config = data_loader.read_json_badly("config/app_config.json")

    out = ""
    out = out + legacy_utils.line("=") + "\n"
    out = out + "FINANCIAL OPERATIONS MANAGEMENT REPORT\n"
    out = out + legacy_utils.line("=") + "\n"
    out = out + "Company: " + config["company_name"] + "\n"
    out = out + "Financial Year: " + config["financial_year"] + "\n"
    out = out + "Currency: " + config["currency"] + "\n"
    out = out + "Batch ID: " + config["legacy_batch_id"] + "\n"
    out = out + "Generated On: " + legacy_utils.today_text() + "\n"
    out = out + "Owner: " + config["report_owner"] + "\n"
    out = out + legacy_utils.line("=") + "\n\n"

    out = out + "EXECUTIVE SUMMARY\n"
    out = out + legacy_utils.line("-") + "\n"
    out = out + "Total expenses: " + legacy_utils.money_text(expense_summary["total"]) + "\n"
    out = out + "Expense count: " + str(expense_summary["count"]) + "\n"
    out = out + "Average expense: " + legacy_utils.money_text(expense_summary["avg"]) + "\n"
    out = out + "Total cloud spend: " + legacy_utils.money_text(expense_summary["cloud_total"]) + "\n"
    out = out + "Total travel spend: " + legacy_utils.money_text(expense_summary["travel_total"]) + "\n"
    out = out + "Biggest vendor: " + expense_summary["biggest_vendor"] + " (" + legacy_utils.money_text(expense_summary["biggest_vendor_amount"]) + ")\n"
    out = out + "Biggest department: " + expense_summary["biggest_department"] + " (" + legacy_utils.money_text(expense_summary["biggest_department_amount"]) + ")\n"
    out = out + "\n"

    unpaid = 0
    overdue = 0
    disputed = 0
    invoice_total_due = 0
    invoice_tax_total = 0
    late_fee_total = 0
    for i in invoice_rows:
        invoice_total_due = invoice_total_due + float(i["total_due"])
        invoice_tax_total = invoice_tax_total + float(i["tax"])
        late_fee_total = late_fee_total + float(i["late_fee"])
        if i["new_status"] != "PAID":
            unpaid = unpaid + float(i["total_due"])
        if i["new_status"] == "OVERDUE":
            overdue = overdue + 1
        if i["new_status"] == "DISPUTED":
            disputed = disputed + 1

    out = out + "Invoice total due: " + legacy_utils.money_text(invoice_total_due) + "\n"
    out = out + "Invoice unpaid exposure: " + legacy_utils.money_text(unpaid) + "\n"
    out = out + "Invoice tax amount: " + legacy_utils.money_text(invoice_tax_total) + "\n"
    out = out + "Invoice late fees: " + legacy_utils.money_text(late_fee_total) + "\n"
    out = out + "Overdue invoices: " + str(overdue) + "\n"
    out = out + "Disputed invoices: " + str(disputed) + "\n"
    out = out + "\n"

    out = out + "BUDGET STATUS\n"
    out = out + legacy_utils.line("-") + "\n"

    over_count = 0
    no_budget_count = 0
    for b in budget_rows:
        if b["status"] == "OVER" or b["status"] == "BADLY_OVER":
            over_count = over_count + 1
        if b["status"] == "NO_BUDGET":
            no_budget_count = no_budget_count + 1

    out = out + "Budget lines reviewed: " + str(len(budget_rows)) + "\n"
    out = out + "Over-budget lines: " + str(over_count) + "\n"
    out = out + "Lines with no budget: " + str(no_budget_count) + "\n\n"

    for b in budget_rows:
        out = out + b["department"] + " | " + b["category"] + " | Budget " + legacy_utils.money_text(b["budget"]) + " | Actual " + legacy_utils.money_text(b["actual"]) + " | " + b["status"] + " | Used " + str(b["used_percent"]) + "%\n"

    out = out + "\n"
    out = out + "EXPENSE SUMMARY BY DEPARTMENT\n"
    out = out + legacy_utils.line("-") + "\n"
    for d in expense_summary["dept"]:
        out = out + d + ": " + legacy_utils.money_text(expense_summary["dept"][d]) + "\n"

    out = out + "\n"
    out = out + "EXPENSE SUMMARY BY CATEGORY\n"
    out = out + legacy_utils.line("-") + "\n"
    for c in expense_summary["cat"]:
        out = out + c + ": " + legacy_utils.money_text(expense_summary["cat"][c]) + "\n"

    out = out + "\n"
    out = out + "EXPENSE SUMMARY BY PROJECT\n"
    out = out + legacy_utils.line("-") + "\n"
    for p in expense_summary["project"]:
        out = out + p + ": " + legacy_utils.money_text(expense_summary["project"][p]) + "\n"

    out = out + "\n"
    out = out + "INVOICE STATUS\n"
    out = out + legacy_utils.line("-") + "\n"
    for i in invoice_rows:
        out = out + i["invoice_id"] + " | " + i["vendor"] + " | " + i["department"] + " | " + i["new_status"] + " | Due " + legacy_utils.money_text(i["total_due"]) + " | Risk " + i["risk"] + "\n"

    out = out + "\n"
    out = out + "COST ALLOCATION\n"
    out = out + legacy_utils.line("-") + "\n"
    total_allocation = 0
    for a in allocation_rows:
        total_allocation = total_allocation + float(a["allocated_amount"])
        if a["department"] != "":
            out = out + a["type"] + " | " + a["name"] + " | Dept " + a["department"] + " | " + str(a["percent"]) + "% | " + legacy_utils.money_text(a["allocated_amount"]) + "\n"
        else:
            out = out + a["type"] + " | " + a["name"] + " | Project " + a["project"] + " | " + str(a["percent"]) + "% | " + legacy_utils.money_text(a["allocated_amount"]) + "\n"

    out = out + "\n"
    out = out + "Total allocated cost: " + legacy_utils.money_text(total_allocation) + "\n"
    out = out + "\n"

    out = out + "RISK FLAGS\n"
    out = out + legacy_utils.line("-") + "\n"
    if len(expense_summary["bad"]) == 0:
        out = out + "No suspicious expense rows found.\n"
    else:
        for r in expense_summary["bad"]:
            out = out + "Expense " + r["expense_id"] + " | " + r["employee"] + " | " + r["department"] + " | " + legacy_utils.money_text(r["amount"]) + " | " + r["reason"] + "\n"

    if len(expense_summary["not_approved"]) > 0:
        out = out + "\nUnapproved expenses:\n"
        for r in expense_summary["not_approved"]:
            out = out + r["expense_id"] + " | " + r["employee"] + " | " + r["department"] + " | " + r["category"] + " | " + r["amount"] + "\n"

    out = out + "\n"
    out = out + "DEPARTMENT HEALTH WORDS\n"
    out = out + legacy_utils.line("-") + "\n"
    # Direct calls to other modules from report code.
    # This creates hidden file IO and makes this hard to test.
    for d in expense_summary["dept"]:
        out = out + d + ": " + budgeting.budget_health_word(d) + "\n"

    out = out + "\n"
    out = out + "LEGACY NOTES\n"
    out = out + legacy_utils.line("-") + "\n"
    out = out + "1. All numbers are based on sample CSV and JSON files.\n"
    out = out + "2. Tax and late fee logic is hardcoded in invoice_processing.py.\n"
    out = out + "3. Allocation assumes four months of shared costs.\n"
    out = out + "4. Budgeting ignores currency conversion.\n"
    out = out + "5. This report function mixes data access, business logic, and presentation.\n"
    out = out + legacy_utils.line("=") + "\n"

    return out


def print_quick_dashboard():
    b = budgeting.run_budgeting_thing()
    e = expense_tracking.run_expense_tracking_report()
    i = invoice_processing.process_all_invoices()
    c = cost_allocation.allocate_all_costs()
    print(make_big_report(b, e, i, c))
