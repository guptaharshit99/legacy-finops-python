import json
import csv
from legacyfin import globals as g


def allocate_all_costs():
    # Allocates shared costs using percentage rules.
    # This contains poor naming, duplicate data loading, and magic month count.
    f = open(g.COST_CENTER_FILE, "r")
    data = json.loads(f.read())
    f.close()

    ff = open(g.EXPENSE_FILE, "r")
    rr = csv.DictReader(ff)
    expenses = []
    for e in rr:
        expenses.append(e)
    ff.close()

    allocations = []

    for sc in data["shared_costs"]:
        nm = sc["name"]
        monthly = float(sc["monthly_amount"])
        annualish = monthly * 4  # Magic value: current sample period is Jan-Apr.
        allocation = sc["allocation"]

        for dept in allocation:
            pct = float(allocation[dept])
            amount = round((annualish * pct) / 100, 2)
            allocations.append({
                "type": "shared",
                "name": nm,
                "department": dept,
                "project": "",
                "percent": pct,
                "allocated_amount": amount
            })

    project_spend = {}
    for e in expenses:
        p = e["project"]
        if p not in project_spend:
            project_spend[p] = 0
        project_spend[p] = project_spend[p] + float(e["amount"])

    rates = data["project_overhead_rate"]
    for p in project_spend:
        rate = 5
        if p in rates:
            rate = float(rates[p])
        overhead = round(project_spend[p] * rate / 100, 2)
        allocations.append({
            "type": "project_overhead",
            "name": "Project overhead",
            "department": "",
            "project": p,
            "percent": rate,
            "allocated_amount": overhead
        })

    return allocations


def allocation_by_department():
    rows = allocate_all_costs()
    d = {}
    for r in rows:
        if r["department"] != "":
            if r["department"] not in d:
                d[r["department"]] = 0
            d[r["department"]] = d[r["department"]] + float(r["allocated_amount"])
    return d


def allocation_by_project():
    rows = allocate_all_costs()
    d = {}
    for r in rows:
        if r["project"] != "":
            if r["project"] not in d:
                d[r["project"]] = 0
            d[r["project"]] = d[r["project"]] + float(r["allocated_amount"])
    return d


def print_allocations():
    x = allocate_all_costs()
    for r in x:
        print(r["type"], r["name"], r["department"], r["project"], r["allocated_amount"])
