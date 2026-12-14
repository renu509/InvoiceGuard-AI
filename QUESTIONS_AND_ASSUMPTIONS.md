# Questions & Assumptions — InvoiceGuard AI

## 1. Questions Considered

1. What invoice fields are essential for review?
2. How should missing or incomplete information be handled?
3. How can duplicate invoices be identified?
4. Which calculations should be checked automatically?
5. Should the application approve payments?

## 2. Assumptions

- Invoices are uploaded as PDF documents.
- PDFs contain selectable text.
- Vendor name and invoice number are used to identify potential duplicates.
- Missing mandatory fields require human verification.
- Line-item amounts should equal quantity multiplied by unit price.
- Grand total should equal subtotal plus tax.
- AI-extracted information must be checked against the original invoice.
- The application is a review assistant, not a payment approval system.

## 3. Decisions

- Used Gemini for structured invoice information extraction.
- Used Python for deterministic financial checks.
- Used SQLite for invoice history.
- Used Streamlit for a simple review interface.
- Prevented invoices with detected issues from being treated as ready for clerk review.

## 4. Limitations

- Scanned PDFs requiring OCR are unsupported.
- Gemini availability can affect extraction.
- Only five synthetic test invoices were used.
- Advanced duplicate matching and accounting-system integration are not implemented.

## 5. Further Questions for a Real Deployment

- What invoice formats and currencies does the council accept?
- Are there council-specific tax and procurement rules?
- What user permissions and audit requirements apply?
- What accounting system should receive verified invoice records?