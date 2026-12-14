
import streamlit as st
import pandas as pd
import json

from extractor import extract_pdf_text, extract_invoice
from validator import validate_invoice
from database import (
    initialize_database,
    get_all_invoices,
    save_invoice
)

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="InvoiceGuard AI",
    page_icon="🧾",
    layout="wide"
)

initialize_database()

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background-color: #f5f7fb;
}
.main-title {
    font-size: 34px;
    font-weight: 800;
    color: #172554;
}
.subtitle {
    color: #64748b;
    font-size: 15px;
}
div[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #e2e8f0;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

st.sidebar.title("🧾 InvoiceGuard AI")
st.sidebar.caption("Intelligent Invoice Verification")

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Upload Invoice", "Invoice History", "About"]
)

st.sidebar.divider()
st.sidebar.caption("AI-powered accounts payable assistant")

# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.markdown(
        '<p class="main-title">Invoice Verification Dashboard</p>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<p class="subtitle">Monitor extracted and verified invoices.</p>',
        unsafe_allow_html=True
    )

    records = get_all_invoices()

    total = len(records)
    flagged = sum(
        1 for r in records
        if r["invoice_data"]
        and json.loads(r["invoice_data"]).get("review_status")
        != "READY FOR CLERK REVIEW"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Processed Invoices", total)
    col2.metric("Flagged Invoices", flagged)
    col3.metric("Recorded Total", f"{sum(r['total'] or 0 for r in records):,.2f}")

    st.subheader("Recent Invoices")

    if records:
        df = pd.DataFrame([
            {
                "Vendor": r["vendor"],
                "Invoice Number": r["invoice_number"],
                "Date": r["invoice_date"],
                "Total": r["total"],
                "Currency": r["currency"]
            }
            for r in records[:10]
        ])

        st.dataframe(df, use_container_width=True)
    else:
        st.info("No invoices recorded yet. Upload your first invoice.")

# ---------------- UPLOAD INVOICE ----------------

elif page == "Upload Invoice":

    st.title("📤 Upload & Analyze Invoice")
    st.write("Upload a PDF invoice to extract and verify its information.")

    uploaded_file = st.file_uploader(
        "Choose an invoice PDF",
        type=["pdf"]
    )

    if uploaded_file:

        st.success(f"Uploaded: {uploaded_file.name}")

        if st.button("🚀 Analyze Invoice", type="primary"):

            try:
                with st.spinner("Reading invoice PDF..."):

                    pdf_bytes = uploaded_file.getvalue()
                    pdf_text = extract_pdf_text(pdf_bytes)

                    if not pdf_text:
                        st.error(
                            "No selectable text found. "
                            "This version does not yet support scanned PDF OCR."
                        )
                        st.stop()

                with st.spinner("Gemini AI is extracting invoice data..."):

                    invoice = extract_invoice(pdf_text)

                existing_records = get_all_invoices()

                verification = validate_invoice(
                    invoice,
                    existing_records
                )

                st.session_state["invoice"] = invoice
                st.session_state["verification"] = verification

            except Exception as e:
                st.error(f"Analysis failed: {str(e)}")

    # Display extracted data
    if "invoice" in st.session_state:

        invoice = st.session_state["invoice"]
        verification = st.session_state["verification"]

        st.divider()
        st.subheader("📋 Extracted Invoice Details")

        col1, col2 = st.columns(2)

        with col1:
            vendor = st.text_input(
                "Vendor Name",
                value=invoice.get("vendor") or ""
            )

            invoice_number = st.text_input(
                "Invoice Number",
                value=invoice.get("invoice_number") or ""
            )

            invoice_date = st.text_input(
                "Invoice Date",
                value=invoice.get("invoice_date") or ""
            )

        with col2:
            due_date = st.text_input(
                "Due Date",
                value=invoice.get("due_date") or ""
            )

            currency = st.text_input(
                "Currency",
                value=invoice.get("currency") or ""
            )

            st.caption("Extracted amounts should be checked against the original PDF.")

        st.subheader("Line Items")

        items = invoice.get("line_items") or []

        if items:
            item_df = pd.DataFrame(items)
        else:
            item_df = pd.DataFrame(
                columns=["description", "quantity", "unit_price", "amount"]
            )

        edited_items = st.data_editor(
            item_df,
            num_rows="dynamic",
            use_container_width=True,
            key="invoice_items"
        )

        st.subheader("Invoice Totals")

        col1, col2, col3 = st.columns(3)

        subtotal = col1.number_input(
            "Subtotal",
            value=float(invoice.get("subtotal") or 0),
            format="%.2f"
        )

        tax = col2.number_input(
            "Tax",
            value=float(invoice.get("tax") or 0),
            format="%.2f"
        )

        total = col3.number_input(
            "Grand Total",
            value=float(invoice.get("total") or 0),
            format="%.2f"
        )

        # Build corrected invoice
        corrected_invoice = {
            "vendor": vendor,
            "invoice_number": invoice_number,
            "invoice_date": invoice_date,
            "due_date": due_date,
            "currency": currency,
            "line_items": edited_items.to_dict(orient="records"),
            "subtotal": subtotal,
            "tax": tax,
            "total": total
        }

        # Validate the corrected data again
        current_records = get_all_invoices()

        corrected_verification = validate_invoice(
            corrected_invoice,
            current_records
        )

        st.divider()
        st.subheader("🔍 Verification Results")

        status = corrected_verification["status"]

        if status == "READY FOR CLERK REVIEW":
            st.success("✓ All implemented checks passed. Ready for clerk review.")

        elif status == "POTENTIAL DUPLICATE":
            st.error("⚠ Potential duplicate invoice detected.")

        else:
            st.warning("⚠ Human verification required.")

        for error in corrected_verification["errors"]:
            st.error(error)

        for warning in corrected_verification["warnings"]:
            st.warning(warning)

        st.info(
            "This tool assists invoice review. "
            "It does not authorize or execute payments."
        )

        st.divider()

        if st.button("💾 Confirm & Save Invoice", type="primary"):

            if corrected_verification["status"] != "READY FOR CLERK REVIEW":
                st.error(
                    "This invoice cannot be saved as ready for review. "
                    "Resolve the flags and analyze it again."
                )
            else:
                corrected_invoice["review_status"] = corrected_verification["status"]
                success = save_invoice(corrected_invoice)

                if success:
                    st.success(
                        "Invoice recorded successfully after clerk confirmation."
                    )
                    st.session_state.pop("invoice", None)
                    st.session_state.pop("verification", None)
                    st.rerun()
                else:
                    st.error(
                        "Invoice already exists in the database. "
                        "Potential duplicate detected."
                    )

# ---------------- HISTORY ----------------

elif page == "Invoice History":

    st.title("📚 Invoice History")

    records = get_all_invoices()

    if records:

        history = pd.DataFrame([
            {
                "Vendor": r["vendor"],
                "Invoice Number": r["invoice_number"],
                "Date": r["invoice_date"],
                "Total": r["total"],
                "Currency": r["currency"]
            }
            for r in records
        ])

        st.dataframe(history, use_container_width=True)

    else:
        st.info("No saved invoices available.")

# ---------------- ABOUT ----------------

elif page == "About":

    st.title("About InvoiceGuard AI")

    st.write("""
    InvoiceGuard AI is an AI-assisted invoice extraction
    and verification application.

    **Core capabilities**

    - PDF text extraction
    - Gemini-powered structured data extraction
    - Invoice field validation
    - Line-item arithmetic checks
    - Duplicate invoice detection
    - Human-in-the-loop verification
    - SQLite invoice history

    **Important:** This is a prototype. It does not connect
    to a council payment system or authorize payments.
    """)

    st.caption("Built with Python, Streamlit, Gemini AI and SQLite.")
