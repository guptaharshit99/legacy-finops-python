import csv
from legacyfin import globals as g


def run_expense_tracking_report():
    # Very messy summary builder.
    ff = open(g.EXPENSE_FILE, "r")
    rr = csv.DictReader(ff)
    rows = []
    for x in rr:
        rows.append(x)
    ff.close()

    summary = {}
    by_dept = {}
    by_cat = {}
    by_project = {}
    by_vendor = {}
    bad_rows = []
    not_approved = []
    small_rows = []
    travel_total = 0
    cloud_total = 0
    count = 0
    total = 0

    for r in rows:
        count = count + 1
        a = float(r["amount"])
        total = total + a

        d = r["department"]
        c = r["category"]
        p = r["project"]
        v = r["vendor"]

        if d not in by_dept:
            by_dept[d] = 0
        by_dept[d] = by_dept[d] + a

        if c not in by_cat:
            by_cat[c] = 0
        by_cat[c] = by_cat[c] + a

        if p not in by_project:
            by_project[p] = 0
        by_project[p] = by_project[p] + a

        if v not in by_vendor:
            by_vendor[v] = 0
        by_vendor[v] = by_vendor[v] + a

        if c == "Travel":
            travel_total = travel_total + a
        if c == "Cloud":
            cloud_total = cloud_total + a

        # Hardcoded old suspicious logic.
        if a > 5000:
            bad_rows.append({
                "expense_id": r["expense_id"],
                "reason": "amount above 5000",
                "amount": a,
                "employee": r["employee"],
                "department": d
            })

        if c == "Travel" and a > 4500:
            bad_rows.append({
                "expense_id": r["expense_id"],
                "reason": "expensive travel",
                "amount": a,
                "employee": r["employee"],
                "department": d
            })

        if c == "Cloud" and a > 10000:
            bad_rows.append({
                "expense_id": r["expense_id"],
                "reason": "large cloud charge",
                "amount": a,
                "employee": r["employee"],
                "department": d
            })

        if r["approved"] != "Y":
            not_approved.append(r)

        if a < 1000:
            small_rows.append(r)

    biggest_vendor = ""
    biggest_vendor_amount = 0
    for k in by_vendor:
        if by_vendor[k] > biggest_vendor_amount:
            biggest_vendor = k
            biggest_vendor_amount = by_vendor[k]

    biggest_department = ""
    biggest_department_amount = 0
    for k in by_dept:
        if by_dept[k] > biggest_department_amount:
            biggest_department = k
            biggest_department_amount = by_dept[k]

    # The summary dictionary is inconsistent on purpose.
    summary["total"] = total
    summary["count"] = count
    summary["dept"] = by_dept
    summary["cat"] = by_cat
    summary["project"] = by_project
    summary["vendor"] = by_vendor
    summary["bad"] = bad_rows
    summary["not_approved"] = not_approved
    summary["small"] = small_rows
    summary["travel_total"] = travel_total
    summary["cloud_total"] = cloud_total
    summary["biggest_vendor"] = biggest_vendor
    summary["biggest_vendor_amount"] = biggest_vendor_amount
    summary["biggest_department"] = biggest_department
    summary["biggest_department_amount"] = biggest_department_amount
    summary["avg"] = total / count

    return summary


def print_expense_rows():
    f = open(g.EXPENSE_FILE, "r")
    r = csv.DictReader(f)
    for x in r:
        print(x)
    f.close()


def get_employee_total(employee):
    # Another duplicate CSV scan.
    f = open(g.EXPENSE_FILE, "r")
    r = csv.DictReader(f)
    t = 0
    for row in r:
        if row["employee"] == employee:
            t = t + float(row["amount"])
    f.close()
    return t


def old_category_report(cat):
    # Similar to report above but worse.
    f = open(g.EXPENSE_FILE, "r")
    r = csv.DictReader(f)
    total = 0
    lines = []
    for row in r:
        if row["category"] == cat:
            total = total + float(row["amount"])
            lines.append(row["expense_id"] + " " + row["department"] + " " + row["amount"])
    f.close()
    print("Category:", cat)
    print("Total:", total)
    for l in lines:
        print(l)
    return total


def find_expenses_over(n):
    f = open(g.EXPENSE_FILE, "r")
    r = csv.DictReader(f)
    arr = []
    for row in r:
        if float(row["amount"]) > n:
            arr.append(row)
    f.close()
    return arr
