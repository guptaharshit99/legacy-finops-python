import os
from legacyfin import budgeting
from legacyfin import expense_tracking
from legacyfin import invoice_processing
from legacyfin import cost_allocation
from legacyfin import financial_reporting
from legacyfin import globals as g


def banner():
    print("")
    print("===================================================")
    print("        LEGACY FINOPS MANAGEMENT SYSTEM")
    print("===================================================")
    print("This is an old internal finance operations script.")
    print("It loads CSV/JSON files and creates financial output.")
    print("===================================================")
    print("")


def do_everything():
    # This function intentionally does too many things.
    # It is a good candidate for refactoring.
    banner()

    print("Loading config from:", g.CONFIG_FILE)
    print("Loading data from folder:", g.DATA_FOLDER)
    print("")

    print("[1/5] Running budget analysis...")
    b = budgeting.run_budgeting_thing()
    print("Budget rows processed:", len(b))
    print("")

    print("[2/5] Running expense tracking...")
    e = expense_tracking.run_expense_tracking_report()
    print("Expense summary keys:", len(e))
    print("")

    print("[3/5] Processing invoices...")
    inv = invoice_processing.process_all_invoices()
    print("Invoice rows processed:", len(inv))
    print("")

    print("[4/5] Running cost allocation...")
    ca = cost_allocation.allocate_all_costs()
    print("Allocation rows:", len(ca))
    print("")

    print("[5/5] Generating management report...")
    final_text = financial_reporting.make_big_report(b, e, inv, ca)

    if not os.path.exists("output"):
        os.mkdir("output")

    f = open("output/financial_report.txt", "w")
    f.write(final_text)
    f.close()

    print("")
    print("Report written to output/financial_report.txt")
    print("")
    print(final_text)


if __name__ == "__main__":
    do_everything()
