import datetime


def money(x):
    # Bad conversion helper. Crashes on bad input.
    return float(x)


def money_text(x):
    return "$" + str(round(float(x), 2))


def today_text():
    return str(datetime.date.today())


def parse_date(x):
    # This assumes correct yyyy-mm-dd format.
    y, m, d = x.split("-")
    return datetime.date(int(y), int(m), int(d))


def days_between(a, b):
    aa = parse_date(a)
    bb = parse_date(b)
    return (bb - aa).days


def weird_yes_no(v):
    if v == "Y":
        return True
    if v == "YES":
        return True
    if v == "true":
        return True
    if v == "True":
        return True
    return False


def line(char):
    return char * 70


def print_rows(rows):
    for r in rows:
        print(r)


def percent(x, y):
    # No divide-by-zero handling.
    return round((float(x) / float(y)) * 100, 2)


def legacy_round(x):
    # Repeated odd financial rounding from old system.
    return round(float(x) + 0.0000001, 2)


def upper_dirty(x):
    return str(x).strip().upper()


def find_by_name_badly(rows, column, value):
    # Linear search everywhere.
    found = []
    for r in rows:
        if r[column] == value:
            found.append(r)
    return found
