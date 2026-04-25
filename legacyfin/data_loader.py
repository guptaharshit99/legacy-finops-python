import csv
import json


def read_csv_badly(filename):
    # Very small helper, but still not robust.
    # No error handling, no encoding controls, no validation.
    f = open(filename, "r")
    rows = []
    reader = csv.DictReader(f)
    for r in reader:
        rows.append(r)
    f.close()
    return rows


def read_json_badly(filename):
    f = open(filename, "r")
    data = json.loads(f.read())
    f.close()
    return data


def load_everything_because_why_not():
    # This function loads a bunch of files and returns a confusing dictionary.
    expenses = read_csv_badly("data/expenses.csv")
    invoices = read_csv_badly("data/invoices.csv")
    departments = read_csv_badly("data/departments.csv")
    projects = read_json_badly("data/projects.json")
    config = read_json_badly("config/app_config.json")
    budgets = read_json_badly("config/budget_rules.json")
    cost_centers = read_json_badly("data/cost_centers.json")
    return {
        "e": expenses,
        "i": invoices,
        "d": departments,
        "p": projects,
        "c": config,
        "b": budgets,
        "cc": cost_centers
    }


def dump_text_file(filename, text):
    x = open(filename, "w")
    x.write(text)
    x.close()
