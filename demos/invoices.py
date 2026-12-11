import argparse
from decimal import Decimal
import json
from pathlib import Path
import re
from xml.etree import ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parents[1]
FIELDS = ("Invoice number", "Supplier", "Project code", "Total", "Currency")
SHEET_NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
OFFICE_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PACKAGE_REL = "http://schemas.openxmlformats.org/package/2006/relationships"
CONTENT_TYPES = "http://schemas.openxmlformats.org/package/2006/content-types"


def review_invoices(records):
    ready, review = [], []
    for record in records:
        number, supplier, project, raw_total, currency = (
            str(record.get(key) or "").strip()
            for key in ("invoice_number", "supplier", "project_code", "total", "currency")
        )
        problems = [
            f"Missing {label}"
            for label, value in zip(FIELDS[:3], (number, supplier, project))
            if not value
        ]
        if not re.fullmatch(r"[0-9]+(?:\.[0-9]{1,2})?", raw_total):
            problems.append("Invalid total")
        if not re.fullmatch(r"[A-Z]{3}", currency):
            problems.append("Invalid currency code")
        if problems:
            review.append((number, supplier, project, raw_total, currency, ", ".join(problems)))
        else:
            ready.append((number, supplier, project, Decimal(raw_total), currency))
    return ready, review


def worksheet(rows):
    sheet = ET.Element("worksheet", xmlns=SHEET_NS)
    data = ET.SubElement(sheet, "sheetData")
    for index, values in enumerate(rows, start=1):
        row = ET.SubElement(data, "row", r=str(index))
        for column, value in zip("ABCDEF", values):
            cell = ET.SubElement(row, "c", r=f"{column}{index}")
            if isinstance(value, Decimal):
                ET.SubElement(cell, "v").text = format(value, "f")
            else:
                cell.set("t", "inlineStr")
                ET.SubElement(ET.SubElement(cell, "is"), "t").text = value
    return sheet


def write_workbook(path, ready, review):
    types = ET.Element("Types", xmlns=CONTENT_TYPES)
    ET.SubElement(types, "Default", Extension="rels",
                  ContentType="application/vnd.openxmlformats-package.relationships+xml")
    ET.SubElement(types, "Default", Extension="xml", ContentType="application/xml")
    mime = "application/vnd.openxmlformats-officedocument.spreadsheetml"
    ET.SubElement(types, "Override", PartName="/xl/workbook.xml", ContentType=f"{mime}.sheet.main+xml")

    root_links = ET.Element("Relationships", xmlns=PACKAGE_REL)
    ET.SubElement(root_links, "Relationship", Id="rId1",
                  Type=f"{OFFICE_REL}/officeDocument", Target="xl/workbook.xml")

    workbook = ET.Element("workbook", {"xmlns": SHEET_NS, "xmlns:r": OFFICE_REL})
    sheets = ET.SubElement(workbook, "sheets")
    workbook_links = ET.Element("Relationships", xmlns=PACKAGE_REL)
    worksheets = (("Ready", [FIELDS, *ready]), ("Needs review", [(*FIELDS, "Reason"), *review]))

    path.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(path, "w", compression=ZIP_DEFLATED) as package:
        for index, (name, rows) in enumerate(worksheets, start=1):
            target = f"worksheets/sheet{index}.xml"
            rid = f"rId{index}"
            ET.SubElement(sheets, "sheet", {"name": name, "sheetId": str(index), "r:id": rid})
            ET.SubElement(workbook_links, "Relationship", Id=rid,
                          Type=f"{OFFICE_REL}/worksheet", Target=target)
            ET.SubElement(types, "Override", PartName=f"/xl/{target}",
                          ContentType=f"{mime}.worksheet+xml")
            package.writestr(f"xl/{target}", ET.tostring(worksheet(rows), encoding="utf-8"))
        for name, element in (
            ("[Content_Types].xml", types),
            ("_rels/.rels", root_links),
            ("xl/workbook.xml", workbook),
            ("xl/_rels/workbook.xml.rels", workbook_links),
        ):
            package.writestr(name, ET.tostring(element, encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description="Review synthetic invoice OCR records.")
    parser.add_argument("--input", type=Path, default=ROOT / "demos" / "data" / "invoices.json")
    parser.add_argument("--output", type=Path, default=ROOT / "out" / "invoice-review.xlsx")
    args = parser.parse_args()
    ready, review = review_invoices(json.loads(args.input.read_text(encoding="utf-8")))
    write_workbook(args.output, ready, review)
    print(f"{len(ready)} ready, {len(review)} need review. Workbook: {args.output}")


if __name__ == "__main__":
    main()
