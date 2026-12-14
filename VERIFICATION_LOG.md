# InvoiceGuard AI — Verification Log

**Project:** InvoiceGuard AI  
**Testing date:** 14 December 2026  
**Test dataset:** Five synthetic PDF invoices

## Test Results

| Test | Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| 1 | Normal invoice | Ready for clerk review | All implemented checks passed | PASS |
| 2 | Missing invoice number | Human verification required | Missing required field: invoice_number | PASS |
| 3 | Incorrect grand total | Human verification required | Grand total does not match subtotal + tax | PASS |
| 4 | Duplicate invoice | Potential duplicate detected | Vendor and invoice number already exist | PASS |
| 5 | Incorrect line-item amount | Human verification required | Quantity × unit price does not match extracted amount | PASS |

## Detailed Observations

### Test 1 — Normal Invoice
- Vendor: ABC Office Supplies
- Invoice number: INV-1001
- Subtotal: ₹100
- Tax: ₹10
- Total: ₹110
- Observation: Invoice passed the implemented validation checks.

### Test 2 — Missing Invoice Number
- Vendor: Bright Stationery
- Observation: The system identified the missing invoice number and requested human verification.

### Test 3 — Incorrect Grand Total
- Vendor: City Technologies
- Subtotal: ₹100
- Tax: ₹10
- Invoice total: ₹125
- Expected total: ₹110
- Observation: The system flagged the mismatch.

### Test 4 — Duplicate Invoice
- Vendor: ABC Office Supplies
- Invoice number: INV-1001
- Observation: The system detected an existing invoice with the same vendor and invoice number.

### Test 5 — Incorrect Line Item
- Quantity: 2
- Unit price: ₹50
- Extracted amount: ₹80
- Expected amount: ₹100
- Observation: The system flagged the quantity × unit price mismatch.

## Testing Summary

- Total test scenarios: 5
- Passed scenarios: 5
- Failed scenarios: 0

## Limitations
- Testing was performed using synthetic PDF invoices.
- Scanned PDFs requiring OCR are not currently supported.
- AI-extracted values must be checked against the original invoice.
- Validation rules cover only the checks implemented in the application.
- The tool supports invoice review and does not authorize or execute payments.

**Conclusion:** All five designed test scenarios produced their expected verification outcomes. Further testing with real-world invoices is recommended.