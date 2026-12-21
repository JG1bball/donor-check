"""Check nonprofit donation exports locally. Run with --help for usage."""
import argparse
import csv
import re
from collections import Counter
from datetime import date
from pathlib import Path

FIELDS = ["email", "date", "amount"]
MONEY = re.compile(r"\$?([0-9]+|[0-9]{1,3}(?:,[0-9]{3})+)(?:\.([0-9]{1,2}))?")


def check(row):
    email, day, amount = (row[k].strip() for k in FIELDS)
    email = email.lower()
    flags = []
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        flags.append("check_email")
    try:
        if date.fromisoformat(day).isoformat() != day:
            raise ValueError
    except ValueError:
        flags.append("check_date")
    match = MONEY.fullmatch(amount)
    cents = 0
    if match and len(amount) <= 24:
        cents = int(match[1].replace(",", "")) * 100
        cents += int((match[2] or "").ljust(2, "0"))
    if not cents:
        flags.append("check_amount")
    return (email, day, cents), flags


def usd(cents):
    return f"{cents // 100}.{cents % 100:02d}"


def audit(source, target):
    records = []
    with source.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        names = reader.fieldnames or []
        if len(set(names)) != len(names) or not set(FIELDS).issubset(names):
            raise ValueError("Use unique headers including email, date, amount")
        for number, row in enumerate(reader, 1):
            if None in row or None in row.values():
                raise ValueError(f"Wrong column count in record {number}")
            records.append(check(row))

    counts = Counter(key for key, flags in records if not flags)
    ready = total = 0
    with target.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["record", "status", "issues", "email", "date", "amount_usd"])
        for number, (key, flags) in enumerate(records, 1):
            email, day, cents = key
            if counts[key] > 1:
                flags.append("possible_duplicate")
            # Avoid exporting formula-like email values to spreadsheets.
            if email.startswith(("=", "+", "-", "@")) or any(ord(c) < 32 for c in email):
                flags.append("unsafe_email")
            if flags:
                writer.writerow([number, "review", "|".join(flags), "", "", ""])
            else:
                writer.writerow([number, "ready", "", email, day, usd(cents)])
                ready += 1
                total += cents
    return ready, len(records) - ready, usd(total)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Input CSV with email,date,amount")
    parser.add_argument("target", type=Path, help="New report CSV (must not exist)")
    args = parser.parse_args()
    try:
        ready, review, total = audit(args.source, args.target)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    print(f"Ready: {ready} | Review: {review} | Ready total: USD {total}")


if __name__ == "__main__":
    main()
