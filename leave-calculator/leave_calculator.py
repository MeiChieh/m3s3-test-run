"""Annual leave calculator. Follows the leave-policy skill."""
import calendar
import math
from datetime import date

DAYS_PER_YEAR = 25
MAX_CARRY_OVER = 3


def leave_built_up(start, check):
    """Days of leave built up in the year of `check`, to the nearest half day."""
    first = max(start, date(check.year, 1, 1))
    days = (check - first).days + 1
    year_days = 366 if calendar.isleap(check.year) else 365
    return math.floor(DAYS_PER_YEAR * days / year_days * 2 + 0.5) / 2


def balance(start, check, carried_over, taken):
    """Leave balance, or None when the date to check is before the start date."""
    if check < start:
        return None
    return leave_built_up(start, check) + min(carried_over, MAX_CARRY_OVER) - taken


def ask_date(question):
    while True:
        try:
            return date.fromisoformat(input(question))
        except ValueError:
            print("Please use the format YYYY-MM-DD, such as 2027-06-30.")


if __name__ == "__main__":
    start = ask_date("Start date (YYYY-MM-DD): ")
    check = ask_date("Date to check (YYYY-MM-DD): ")
    carried = float(input("Unused days carried over: "))
    taken = float(input("Days taken this year: "))
    result = balance(start, check, carried, taken)
    print("The date to check is before the start date." if result is None else f"Balance: {result:g} days")
