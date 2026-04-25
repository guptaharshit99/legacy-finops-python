import csv
import json
from legacyfin import globals as g


def run_budgeting_thing():
    # Intentionally long and messy.
    # Reads files directly instead of using the shared loader consistently.
    f = open(g.EXPENSE_FILE, "r")
    reader = csv.DictReader(f)
    expense_rows = []
    for row in reader:
        expense_rows.append(row)
    f.close()

    f2 = open(g.BUDGET_FILE, "r")
    budgets = json.loads(f2.read())
    f2.close()

    result = []
    spend_tracker = {}

    for r in expense_rows:
        dept = r["department"]
        cat = r["category"]
        amt = float(r["amount"])

        if dept not in spend_tracker:
            spend_tracker[dept] = {}

        if cat not in spend_tracker[dept]:
            spend_tracker[dept][cat] = 0

        spend_tracker[dept][cat] = spend_tracker[dept][cat] + amt

    # Duplicated-ish logic and weird output structure.
    for dept in budgets:
        cats = budgets[dept]
        for cat in cats:
            limit = float(cats[cat])
            actual = 0
            if dept in spend_tracker:
                if cat in spend_tracker[dept]:
                    actual = spend_tracker[dept][cat]

            diff = limit - actual
            status = "OK"
            if actual > limit:
                status = "OVER"
            if actual > limit * 1.25:
                status = "BADLY_OVER"
            if actual == 0:
                status = "NO_SPEND"

            pct = 0
            if limit != 0:
                pct = round((actual / limit) * 100, 2)

            msg = ""
            if status == "OVER":
                msg = "Budget exceeded"
            elif status == "BADLY_OVER":
                msg = "Budget badly exceeded"
            elif status == "NO_SPEND":
                msg = "No spending found"
            else:
                msg = "Within budget"

            result.append({
                "department": dept,
                "category": cat,
                "budget": limit,
                "actual": actual,
                "remaining": diff,
                "status": status,
                "used_percent": pct,
                "message": msg
            })

    # More old-style manual check for expenses not in budget file.
    for dept in spend_tracker:
        for cat in spend_tracker[dept]:
            found = False
            if dept in budgets:
                if cat in budgets[dept]:
                    found = True
            if found == False:
                result.append({
                    "department": dept,
                    "category": cat,
                    "budget": 0,
                    "actual": spend_tracker[dept][cat],
                    "remaining": 0 - spend_tracker[dept][cat],
                    "status": "NO_BUDGET",
                    "used_percent": 999,
                    "message": "Spend exists but no budget configured"
                })

    return result


def print_budget_summary():
    x = run_budgeting_thing()
    print("BUDGET SUMMARY")
    print("--------------")
    for r in x:
        print(r["department"], r["category"], r["budget"], r["actual"], r["status"])


def get_total_budget_for_department(deptname):
    # Duplicates JSON loading.
    f2 = open(g.BUDGET_FILE, "r")
    budgets = json.loads(f2.read())
    f2.close()

    total = 0
    if deptname in budgets:
        for c in budgets[deptname]:
            total = total + float(budgets[deptname][c])
    return total


def get_total_actual_for_department(deptname):
    # Duplicates CSV reading.
    f = open(g.EXPENSE_FILE, "r")
    reader = csv.DictReader(f)
    total = 0
    for row in reader:
        if row["department"] == deptname:
            total = total + float(row["amount"])
    f.close()
    return total


def budget_health_word(deptname):
    b = get_total_budget_for_department(deptname)
    a = get_total_actual_for_department(deptname)
    if b == 0:
        return "UNKNOWN"
    p = (a / b) * 100
    if p < 50:
        return "LOW"
    if p < 90:
        return "NORMAL"
    if p < 100:
        return "WATCH"
    if p < 125:
        return "OVER"
    return "CRITICAL"
