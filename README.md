# InvoiceGuard AI
### AI-Powered Invoice Extraction and Verification Assistant

## 1. Overview

InvoiceGuard AI is an invoice processing assistant designed to help city council finance teams review supplier invoices more efficiently.

The application uses Google's Gemini AI to extract structured information from PDF invoices and Python-based validation rules to identify missing information, incorrect calculations, and potential duplicate invoices.

It supports human review before an invoice is considered ready for clerk review.

**Important:** InvoiceGuard AI assists with invoice verification. It does not authorize or execute payments.

## 2. Key Features

- PDF invoice upload.
- AI-powered invoice information extraction.
- Vendor, invoice number, dates, line items, subtotal, tax and total extraction.
- Line-item calculation validation.
- Subtotal and grand-total verification.
- Duplicate invoice detection using vendor name and invoice number.
- Human-review flags for incomplete or inconsistent invoices.
- Editable extracted information.
- SQLite-based invoice history.
- Streamlit dashboard.

## 3. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| User Interface | Streamlit |
| AI Extraction | Google Gemini API |
| PDF Text Extraction | PyMuPDF |
| Database | SQLite |
| Data Processing | Python |
| Configuration | python-dotenv |

## 4. Project Architecture

The application follows a modular architecture:

1. `app.py` — Streamlit user interface and application workflow.
2. `extractor.py` — Extracts PDF text and uses Gemini to generate structured invoice data.
3. `validator.py` — Performs deterministic invoice validation checks.
4. `database.py` — Stores and retrieves invoice records using SQLite.
5. `samples/` — Contains synthetic invoices used for testing.

### Processing Workflow

PDF Upload → Text Extraction → Gemini AI Extraction → Validation Rules → Human Review → SQLite Storage

## 5. Validation Rules

The application implements the following checks:

- Required fields: Vendor, invoice number, invoice date and total.
- Duplicate detection based on vendor and invoice number.
- Line-item calculation: Quantity × Unit Price should match the extracted amount.
- Subtotal verification against line-item amounts.
- Grand-total verification against subtotal plus tax.

Invoices with detected issues are flagged for human verification.

## 6. Setup Instructions

### Prerequisites

- Python 3.11 or compatible version.
- Google Gemini API key.
- Internet connection for AI extraction.

### Installation

Clone the repository:

```bash
git clone https://github.com/renu509/InvoiceGuard-AI
cd InvoiceGuardAI
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
```

Never commit your API key to GitHub.

### Run the Application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal.

## 7. Testing

The application was tested using five synthetic PDF invoices:

| Scenario | Result |
|---|---|
| Normal invoice | Passed |
| Missing invoice number | Passed |
| Incorrect grand total | Passed |
| Duplicate invoice | Passed |
| Incorrect line-item amount | Passed |

Refer to `VERIFICATION_LOG.md` for detailed test observations.

## 8. Assumptions and Limitations

### Assumptions
- Uploaded documents are PDF invoices.
- Invoice information should be extracted without inventing missing values.
- Vendor name and invoice number are used as the duplicate-identification key.
- AI-extracted amounts require human confirmation.

### Limitations
- Scanned PDFs requiring OCR are not currently supported.
- Extraction depends on Gemini API availability.
- Testing has been performed using synthetic invoices.
- Duplicate detection uses vendor name and invoice number rather than advanced fuzzy matching.
- The application does not connect to council accounting or payment systems.

## 9. Future Improvements

- OCR support for scanned invoices.
- Improved duplicate detection.
- More comprehensive tax and currency validation.
- Export verification reports.
- Role-based access control.
- Integration with accounting systems.

## 10. Disclaimer

InvoiceGuard AI is a decision-support tool for invoice review. It does not replace human financial approval, authorize payments, or execute transactions.
