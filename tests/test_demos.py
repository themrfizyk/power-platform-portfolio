import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from demos.invoices import SHEET_NS, review_invoices, write_workbook
from demos.offers import build_offer


DATA = Path(__file__).resolve().parents[1] / "demos" / "data"


class InvoiceDemoTests(unittest.TestCase):
    def test_routes_uncertain_fields_to_review_and_writes_numeric_totals(self):
        records = json.loads((DATA / "invoices.json").read_text(encoding="utf-8"))
        ready, review = review_invoices(records)
        self.assertEqual(len(ready), 1)
        self.assertEqual([row[-1] for row in review], ["Missing Project code", "Invalid total"])

        with TemporaryDirectory() as temp:
            path = Path(temp) / "invoices.xlsx"
            write_workbook(path, ready, review)
            with ZipFile(path) as workbook:
                worksheet = ET.fromstring(workbook.read("xl/worksheets/sheet1.xml"))
                value = worksheet.find(".//s:c[@r='D2']/s:v", {"s": SHEET_NS})
                self.assertEqual(value.text, "1250.50")
                review_xml = workbook.read("xl/worksheets/sheet2.xml").decode("utf-8")
                self.assertIn("Invalid total", review_xml)


class OfferDemoTests(unittest.TestCase):
    def test_prices_offer_and_reuses_identical_document(self):
        inquiry = json.loads((DATA / "inquiry.json").read_text(encoding="utf-8"))
        with TemporaryDirectory() as temp:
            directory = Path(temp)
            first = build_offer(inquiry, directory)
            modified_at = first.stat().st_mtime_ns
            self.assertIn("**Total: 645.00 PLN**", first.read_text(encoding="utf-8"))
            self.assertEqual(build_offer(inquiry, directory), first)
            self.assertEqual(first.stat().st_mtime_ns, modified_at)
            inquiry["items"][0]["quantity"] = 4
            self.assertNotEqual(build_offer(inquiry, directory), first)
            self.assertEqual(len(list(directory.glob("*.md"))), 2)

    def test_rejects_invalid_quantity(self):
        inquiry = json.loads((DATA / "inquiry.json").read_text(encoding="utf-8"))
        inquiry["items"][0]["quantity"] = 0
        with TemporaryDirectory() as temp:
            with self.assertRaisesRegex(ValueError, "positive integer"):
                build_offer(inquiry, Path(temp))


if __name__ == "__main__":
    unittest.main()
