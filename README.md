# Donor Check

Check a donation export before importing it into a nonprofit CRM. This small Python script creates a separate review report and totals only the gifts that pass its checks. It runs locally with no network calls or third-party packages.

## Try it with fictional gifts

Download and extract this repository. Save the following as `gifts.csv` beside `donor_check.py` in a private working directory.

```csv
email,date,amount
avery@example.org,2026-10-05,"$1,250.50"
sam@example.org,2026-10-06,25
SAM@example.org,2026-10-06,25.00
lee@example.org,2026-02-30,15
```

Run with Python 3.10 or newer. On Windows you can substitute `py` for `python3`.

```sh
python3 donor_check.py gifts.csv report.csv
```

Expected output is `Ready: 1 | Review: 3 | Ready total: USD 1250.50`. Choose a new report filename on each run. The script refuses to overwrite files.

## Read the report

- **Ready** rows include a trimmed, lowercased email, calendar date, and USD amount. Email checks are basic syntax checks only.
- **Review** rows list issues and leave the gift details blank. Match the record number to the original CSV, counting the first data record as 1 and skipping blank lines.
- Both of Sam's gifts are flagged because their normalized email, date, and amount match. Check transaction IDs or receipts before deciding whether to count one or both. Lee's date doesn't exist. Resolve exceptions in a working copy and reconcile against the original before importing.
- The ready total excludes all flagged rows. It is a subtotal, not a final fundraising figure.

## Input and privacy

Use a UTF-8 comma-separated file with unique headers including lowercase `email`, `date`, and `amount`. Extra columns are ignored. Use YYYY-MM-DD and positive USD values with up to two decimal places. Quote amounts that include commas. Refunds, missing emails, and unsupported formats require review.

Keep donor files and reports private. Never upload them to GitHub or paste donor details into issues. The report contains email addresses. Use fictional examples for bug reports.

## Development

Run `python3 -m unittest -v` from this directory. Contributions that include a fictional test case are welcome. Licensed under MIT.
