
import fitz
import os

os.makedirs("samples", exist_ok=True)

invoices = [
    {
        "filename": "01_normal_invoice.pdf",
        "content": """
        SUPPLIER: ABC Office Supplies
        INVOICE NUMBER: INV-1001
        INVOICE DATE: 10-12-2026
        DUE DATE: 25-12-2026
        CURRENCY: INR

        ITEM                 QTY   PRICE   AMOUNT
        Office Paper          2     40      80
        Pens                  1     20      20

        SUBTOTAL: 100
        TAX: 10
        GRAND TOTAL: 110
        """
    },
    {
        "filename": "02_missing_invoice_number.pdf",
        "content": """
        SUPPLIER: Bright Stationery
        INVOICE DATE: 11-12-2026
        DUE DATE: 26-12-2026
        CURRENCY: INR

        ITEM                 QTY   PRICE   AMOUNT
        Notebook              2     50      100

        SUBTOTAL: 100
        TAX: 10
        GRAND TOTAL: 110
        """
    },
    {
        "filename": "03_wrong_total.pdf",
        "content": """
        SUPPLIER: City Technologies
        INVOICE NUMBER: CT-2003
        INVOICE DATE: 12-12-2026
        DUE DATE: 27-12-2026
        CURRENCY: INR

        ITEM                 QTY   PRICE   AMOUNT
        Keyboard              2     50      100

        SUBTOTAL: 100
        TAX: 10
        GRAND TOTAL: 125
        """
    },
    {
        "filename": "04_duplicate_invoice.pdf",
        "content": """
        SUPPLIER: ABC Office Supplies
        INVOICE NUMBER: INV-1001
        INVOICE DATE: 10-12-2026
        DUE DATE: 25-12-2026
        CURRENCY: INR

        ITEM                 QTY   PRICE   AMOUNT
        Office Paper          2     40      80
        Pens                  1     20      20

        SUBTOTAL: 100
        TAX: 10
        GRAND TOTAL: 110
        """
    },
    {
        "filename": "05_wrong_line_item.pdf",
        "content": """
        SUPPLIER: Digital World Traders
        INVOICE NUMBER: DW-5005
        INVOICE DATE: 13-12-2026
        DUE DATE: 28-12-2026
        CURRENCY: INR

        ITEM                 QTY   PRICE   AMOUNT
        Computer Mouse        2     50      80

        SUBTOTAL: 80
        TAX: 8
        GRAND TOTAL: 88
        """
    }
]

for invoice in invoices:
    doc = fitz.open()
    page = doc.new_page()

    page.insert_text(
        (60, 70),
        "SUPPLIER INVOICE",
        fontsize=18
    )

    page.insert_textbox(
        fitz.Rect(60, 110, 540, 700),
        invoice["content"],
        fontsize=12,
        lineheight=1.5
    )

    path = os.path.join("samples", invoice["filename"])
    doc.save(path)
    doc.close()

    print("Created:", path)

print("\nAll five test invoices generated.")
