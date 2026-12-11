import argparse
from decimal import Decimal
from hashlib import sha256
import json
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]


def markdown_text(value):
    text = " ".join(str(value).split())
    return re.sub(r"([\\|`*_\[\]<>])", r"\\\1", text)


def build_offer(inquiry, output_dir):
    reference = inquiry["reference"]
    if not re.fullmatch(r"[A-Z0-9-]+", reference):
        raise ValueError("Reference must contain only uppercase letters, digits and hyphens.")
    if not inquiry["items"]:
        raise ValueError("An offer needs at least one service.")

    items = []
    for item in inquiry["items"]:
        quantity = item["quantity"]
        unit_price = item["unit_price"]
        if type(quantity) is not int or quantity < 1:
            raise ValueError("Quantity must be a positive integer.")
        if not isinstance(unit_price, str) or not re.fullmatch(r"[0-9]+(?:\.[0-9]{1,2})?", unit_price):
            raise ValueError("Unit price must be a non-negative amount with up to two decimals.")
        items.append((markdown_text(item["service"]), quantity, Decimal(unit_price)))

    customer = markdown_text(inquiry["customer"])
    lines = [
        f"# XYZ Laboratory sample offer for {reference}", "", f"Prepared for {customer}.", "",
        "| Service | Quantity | Unit price (PLN) | Total (PLN) |",
        "| --- | ---: | ---: | ---: |",
    ]
    grand_total = Decimal("0")
    for service, quantity, unit_price in items:
        line_total = quantity * unit_price
        grand_total += line_total
        lines.append(f"| {service} | {quantity} | {unit_price:.2f} | {line_total:.2f} |")
    lines.extend(["", f"**Total: {grand_total:.2f} PLN**", "", "Synthetic demonstration.", ""])

    document = "\n".join(lines)
    fingerprint = sha256(document.encode("utf-8")).hexdigest()[:16]
    target = output_dir / f"{reference}-{fingerprint}.md"
    output_dir.mkdir(parents=True, exist_ok=True)
    if not target.exists():
        target.write_text(document, encoding="utf-8", newline="\n")
    return target


def main():
    parser = argparse.ArgumentParser(description="Generate an offer from a synthetic laboratory inquiry.")
    parser.add_argument("--input", type=Path, default=ROOT / "demos" / "data" / "inquiry.json")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "out")
    args = parser.parse_args()
    inquiry = json.loads(args.input.read_text(encoding="utf-8"))
    print(f"Offer: {build_offer(inquiry, args.output_dir)}")


if __name__ == "__main__":
    main()
