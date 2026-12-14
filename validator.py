
from decimal import Decimal, InvalidOperation


def to_decimal(value):
    """Safely convert monetary values to Decimal."""
    if value is None or value == "":
        return None

    try:
        return Decimal(str(value))
    except (InvalidOperation, ValueError, TypeError):
        return None


def normalize(value):
    """Normalize text for duplicate comparison."""
    return str(value or "").strip().lower()


def validate_invoice(invoice, existing_invoices=None):
    existing_invoices = existing_invoices or []

    errors = []
    warnings = []

    # 1. Check mandatory fields
    required_fields = [
        "vendor",
        "invoice_number",
        "invoice_date",
        "total"
    ]

    for field in required_fields:
        if invoice.get(field) is None or str(invoice.get(field)).strip() == "":
            errors.append(f"Missing required field: {field}")

    # 2. Duplicate detection
    vendor = normalize(invoice.get("vendor"))
    invoice_number = normalize(invoice.get("invoice_number"))

    duplicate = False

    if vendor and invoice_number:
        for old_invoice in existing_invoices:
            old_vendor = normalize(old_invoice.get("vendor"))
            old_number = normalize(old_invoice.get("invoice_number"))

            if vendor == old_vendor and invoice_number == old_number:
                duplicate = True
                break

    if duplicate:
        errors.append("Potential duplicate: vendor and invoice number already exist.")

    # 3. Check line-item calculations
    line_items = invoice.get("line_items") or []

    for index, item in enumerate(line_items, start=1):
        quantity = to_decimal(item.get("quantity"))
        unit_price = to_decimal(item.get("unit_price"))
        amount = to_decimal(item.get("amount"))

        if quantity is not None and unit_price is not None and amount is not None:
            calculated = quantity * unit_price

            if abs(calculated - amount) > Decimal("0.02"):
                warnings.append(
                    f"Line item {index}: quantity × unit price "
                    f"does not match the extracted amount."
                )

    # 4. Check subtotal against line items
    subtotal = to_decimal(invoice.get("subtotal"))
    total = to_decimal(invoice.get("total"))
    tax = to_decimal(invoice.get("tax"))

    line_amounts = [
        to_decimal(item.get("amount"))
        for item in line_items
    ]

    if line_amounts and all(value is not None for value in line_amounts):
        calculated_subtotal = sum(line_amounts, Decimal("0"))

        if subtotal is not None and abs(
            calculated_subtotal - subtotal
        ) > Decimal("0.02"):
            warnings.append(
                "Line-item sum does not match the extracted subtotal."
            )

    # 5. Check grand total
    if subtotal is not None and tax is not None and total is not None:
        calculated_total = subtotal + tax

        if abs(calculated_total - total) > Decimal("0.02"):
            errors.append(
                "Grand total does not match subtotal + tax."
            )

    # 6. Determine review status
    if duplicate:
        status = "POTENTIAL DUPLICATE"
    elif errors or warnings:
        status = "NEEDS HUMAN REVIEW"
    else:
        status = "READY FOR CLERK REVIEW"

    return {
        "status": status,
        "duplicate": duplicate,
        "errors": errors,
        "warnings": warnings
    }
