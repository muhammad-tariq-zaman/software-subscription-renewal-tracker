"""Track software subscription renewals by date and cost, from a CSV.

Usage: python3 main.py sample-subscriptions.csv [--as-of YYYY-MM-DD]
The CSV holds: subscription, vendor, renewal_date, annual_cost_usd.
Renewal dates are counted from --as-of (default: today). A subscription
is RENEW NOW when it renews within 30 days (or is already overdue),
UPCOMING when it renews within 90 days, otherwise LATER. Subscriptions
are listed soonest first, and the total cost of everything renewing
within 90 days is shown. Rows with a bad date or cost are reported
and skipped.
"""
import argparse
import csv
import sys
from datetime import date

RENEW_NOW_DAYS = 30
UPCOMING_DAYS = 90


def load_subscriptions(path):
    subs = []
    skipped = 0
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try:
                renewal = date.fromisoformat(row["renewal_date"].strip())
                cost = int(row["annual_cost_usd"])
            except (KeyError, TypeError, ValueError):
                skipped += 1
                continue
            subs.append({
                "subscription": row["subscription"], "vendor": row["vendor"],
                "renewal": renewal, "cost": cost,
            })
    return subs, skipped


def days_until(renewal, as_of):
    return (renewal - as_of).days


def verdict(days):
    if days < 0:
        return ("RENEW NOW", f"overdue by {-days} days")
    if days == 0:
        return ("RENEW NOW", "renews today")
    if days <= RENEW_NOW_DAYS:
        return ("RENEW NOW", f"renews in {days} days")
    if days <= UPCOMING_DAYS:
        return ("UPCOMING", f"renews in {days} days")
    return ("LATER", f"renews in {days} days")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", help="subscriptions CSV file")
    parser.add_argument("--as-of", default=None,
                        help="reference date YYYY-MM-DD (default: today)")
    args = parser.parse_args(argv)
    as_of = date.fromisoformat(args.as_of) if args.as_of else date.today()
    subs, skipped = load_subscriptions(args.path)
    print(f"Subscription renewals as of {as_of.isoformat()}: {len(subs)} subscriptions")
    total_90 = 0
    for sub in sorted(subs, key=lambda s: (s["renewal"], s["subscription"])):
        days = days_until(sub["renewal"], as_of)
        label, detail = verdict(days)
        if days <= UPCOMING_DAYS:
            total_90 += sub["cost"]
        print(f"{sub['subscription']} ({sub['vendor']}): renewal "
              f"{sub['renewal'].isoformat()}, ${sub['cost']}/year"
              f" - {label} ({detail})")
    print(f"Total cost of renewals due within 90 days: ${total_90}.")
    if skipped:
        print(f"Skipped {skipped} row(s) with an unreadable date or cost.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
