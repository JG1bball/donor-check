# Donor Check

An offline workspace for nonprofit consultants and development teams. Plan a client engagement, track funding requests and check donation files before a CRM import. The planner and gift checker work independently.

## Start in your browser

1. Open [index.html](index.html) on GitHub and click **Download raw file**. Open the downloaded file in a modern browser. No server, installation or account is needed.
2. Choose **Try a sample plan**. The fictional youth club has a $25,000 goal, $5,000 received and $15,000 in open requests. The remaining gap is $20,000.
3. Edit the $3,000 sponsorship and choose **Pledged**, then **Update item**. The gap should stay the same. Change it to **Received** and check that the gap falls to $17,000.
4. Choose **Save plan as JSON**. Verify your download, then try **New plan** and **Open plan** to restore it. Use a fresh plan for live work.

## Run a weekly development meeting

| Workstream | What to record | Next decision |
| --- | --- | --- |
| Consulting | Assessment, recommendation or deliverable | Who signs off and when? |
| Board development | Recruitment or onboarding milestone | Who makes the introduction? |
| Donor cultivation | Prospect alias and next conversation | Is an ask appropriate? |
| Campaign | Launch or reconciliation task | What needs to happen before launch? |
| Gift request, grant or sponsorship | One entry per funding opportunity | What is the next deadline? |
| Stewardship | Acknowledgment, impact report or renewal | Who will follow up? |

Filter the queue to **Due or overdue**. Assign owners and update deadlines. Use a single funding entry through the life of each request. Open asks include research and prospect stages, pledges and awarded grants awaiting payment. They are unweighted and exclude declined and received items. Split installments into separate entries without double counting. Dashboard totals cover the entire plan regardless of filters.

## Check a gift file

Select **Gift checker** and **Try fictional gifts**. Expect one ready gift totaling $1,250.50, two possible duplicates and one invalid date. For your own export, choose a CSV and map email, date and amount. Use one USD gift per row and ISO dates. Export a report to see every record. The preview lists up to 50 exceptions. Manually reconcile receipts before updating your plan.

The browser accepts UTF-8 CSV files up to 5 MB, 500 columns and 50,000 gifts. Duplicates are checked within a single file only. Column mapping works with compatible CRM exports. There is no direct CRM sync.

## Privacy and limits

- Save before closing. Only added or updated items are included. Keep a separate, versioned JSON file per client, up to 1,000 items per plan.
- This is a single-user tool. Files are unencrypted. Use aliases, avoid sensitive details and store files in approved private storage. Keep gift reports separate from client plans. Never put donor records into GitHub.
- For a pilot, try the fictional walkthrough first. Report issues with fictional rows, expected and actual results, and browser version. Useful feedback includes time spent reconciling a file and false duplicate flags.

## Python command line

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
