import csv
import datetime
from legacyfin import globals as g


def process_all_invoices():
    # Intentionally mixes date logic, tax calculation, late fee calculation,
    # status mapping, and output formatting.
    f = open(g.INVOICE_FILE, "r")
    r = csv.DictReader(f)
    rows = []
    for x in r:
        rows.append(x)
    f.close()

    final = []
    today = datetime.date(2026, 4, 25)  # Hardcoded batch date.

    for row in rows:
        inv_id = row["invoice_id"]
        vendor = row["vendor"]
        dept = row["department"]
        project = row["project"]
        amount = float(row["amount"])
        status = row["status"]
        disputed = row["disputed"]

        parts = row["due_date"].split("-")
        due = datetime.date(int(parts[0]), int(parts[1]), int(parts[2]))

        days_late = (today - due).days
        if days_late < 0:
            days_late = 0

        tax = round(amount * 0.08, 2)

        late_fee = 0
        if status != "PAID":
            if days_late > 0:
                late_fee = round(amount * 0.03, 2)

        final_amount = amount + tax + late_fee

        new_status = status
        if disputed == "Y":
            new_status = "DISPUTED"
        else:
            if status == "PAID":
                new_status = "PAID"
            else:
                if days_late > 0:
                    new_status = "OVERDUE"
                else:
                    new_status = "OPEN"

        if amount > 5000 and status != "PAID":
            risk = "HIGH"
        elif disputed == "Y":
            risk = "HIGH"
        elif days_late > 15:
            risk = "MEDIUM"
        else:
            risk = "LOW"

        final.append({
            "invoice_id": inv_id,
            "vendor": vendor,
            "department": dept,
            "project": project,
            "base_amount": amount,
            "tax": tax,
            "late_fee": late_fee,
            "total_due": final_amount,
            "old_status": status,
            "new_status": new_status,
            "days_late": days_late,
            "risk": risk,
            "disputed": disputed
        })

    return final


def invoice_totals_by_department():
    # Similar scan to process_all_invoices, but duplicated.
    f = open(g.INVOICE_FILE, "r")
    r = csv.DictReader(f)
    d = {}
    for row in r:
        dept = row["department"]
        if dept not in d:
            d[dept] = 0
        d[dept] = d[dept] + float(row["amount"])
    f.close()
    return d


def unpaid_invoice_total():
    f = open(g.INVOICE_FILE, "r")
    r = csv.DictReader(f)
    t = 0
    for row in r:
        if row["status"] != "PAID":
            t = t + float(row["amount"])
    f.close()
    return t


def print_invoice_things():
    rows = process_all_invoices()
    for x in rows:
        print(x["invoice_id"], x["vendor"], x["new_status"], x["total_due"])


def vendor_invoice_total(vendor_name):
    f = open(g.INVOICE_FILE, "r")
    r = csv.DictReader(f)
    total = 0
    for row in r:
        if row["vendor"] == vendor_name:
            total = total + float(row["amount"])
    f.close()
    return total
