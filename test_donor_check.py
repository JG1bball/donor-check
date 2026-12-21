import csv
import tempfile
import unittest
from pathlib import Path

from donor_check import audit


class AuditTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.source = Path(folder.name) / "input.csv"
        self.target = self.source.with_name("report.csv")

    def test_report(self):
        self.source.write_text(
            'email,date,amount\n'
            ' Alex@example.org ,2024-02-29,"$1,200.05"\n'
            'a@example.org,2025-01-01,10\n'
            'A@example.org,2025-01-01,$10.00\n'
            'bad,2025-02-29,1.234\n'
            '=x@example.org,2025-01-01,45\n'
            'a@example.org,2025-01-02,0.10\n',
            encoding="utf-8",
        )
        self.assertEqual(audit(self.source, self.target), (2, 4, "1200.15"))
        with self.target.open(newline="", encoding="utf-8") as report:
            rows = list(csv.DictReader(report))
        self.assertEqual(len(rows), 6)
        self.assertEqual(rows[0]["email"], "alex@example.org")
        for row in rows[1:3]:
            self.assertEqual(row["issues"], "possible_duplicate")
        self.assertEqual(rows[3]["issues"], "check_email|check_date|check_amount")
        self.assertEqual(rows[4]["email"], "")
        with self.assertRaises(FileExistsError):
            audit(self.source, self.target)

    def test_bad_structure(self):
        for data in ["email,date", "email,date,amount\na,b", "email,date,amount,date"]:
            self.source.write_text(data, encoding="utf-8")
            with self.assertRaises(ValueError):
                audit(self.source, self.target)
            self.assertFalse(self.target.exists())
