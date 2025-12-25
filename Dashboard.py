import sys
import os
import streamlit as st
import pandas as pd
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from extractor.text_extractor import extract_text_from_pdf
from validators.variable_validator import compare_variables
st.title("📄 PDF Translation QA Tool")
gb_file = st.file_uploader("Upload GB (English) PDF", type=["pdf"])
tr_file = st.file_uploader("Upload Translated PDF", type=["pdf"])

if gb_file and tr_file:
    with open("gb.pdf", "wb") as f:
        f.write(gb_file.read())

    with open("tr.pdf", "wb") as f:
        f.write(tr_file.read())

    gb_text = extract_text_from_pdf("gb.pdf")
    tr_text = extract_text_from_pdf("tr.pdf")

    issues = []

    for page in gb_text:
        missing_vars, extra_vars = compare_variables(
            gb_text.get(page, ""),
            tr_text.get(page, "")
        )

        if missing_vars:
            issues.append({
                "Page": page,
                "Issue": "Missing Variable",
                "Details": ", ".join(missing_vars),
                "Severity": "High"
            })

    st.dataframe(pd.DataFrame(issues))
