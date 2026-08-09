from __future__ import annotations

from io import BytesIO
import pandas as pd
import streamlit as st

from config import APP_NAME, APP_VERSION, MAX_BATCH_ROWS
from core.batch import analyze_batch
from utils.files import read_uploaded_table
from utils.style import apply_css, footer

st.set_page_config(page_title=f"Batch Analysis · {APP_NAME}", page_icon="📊", layout="wide")
apply_css(); st.title("📊 Batch Analysis")
st.caption("Analyze CSV, TSV, TXT/SMI, XLSX or SDF files. Invalid rows do not stop the rest of the batch.")

uploaded = st.file_uploader("Upload molecular dataset", type=["csv","tsv","txt","smi","smiles","xlsx","xlsm","sdf"])
if uploaded:
    try:
        df = read_uploaded_table(uploaded)
    except Exception as exc:
        st.error(f"Could not read file: {exc}"); st.stop()
    if len(df) > MAX_BATCH_ROWS:
        st.error(f"This v1 deployment limits a batch to {MAX_BATCH_ROWS:,} rows. Split the input into smaller files."); st.stop()
    st.write("Input preview"); st.dataframe(df.head(50), use_container_width=True)
    cols = list(df.columns)
    guess_smiles = next((c for c in cols if c.lower() in {"smiles","canonical smiles","canonical_smiles"}), cols[0] if cols else None)
    c1, c2, c3 = st.columns(3)
    smiles_col = c1.selectbox("SMILES column", cols, index=cols.index(guess_smiles) if guess_smiles in cols else 0)
    name_options = ["(none)"] + cols
    default_name = next((c for c in cols if c.lower() in {"compound","name","compound name"}), "(none)")
    name_col = c2.selectbox("Compound name column", name_options, index=name_options.index(default_name) if default_name in name_options else 0)
    id_col = c3.selectbox("Compound ID column", name_options)
    if st.button("Run batch analysis", type="primary"):
        progress = st.progress(0, text="Starting analysis...")
        with st.spinner("Calculating descriptors and filters..."):
            out, quality = analyze_batch(df, smiles_col, None if name_col == "(none)" else name_col, None if id_col == "(none)" else id_col)
        progress.progress(100, text="Batch analysis complete")
        st.session_state.batch_results = out
        st.session_state.batch_quality = quality

if st.session_state.get("batch_results") is not None:
    out = st.session_state.batch_results.copy(); q = st.session_state.get("batch_quality", {})
    m = st.columns(5)
    for col, label, key in zip(m, ["Total", "Valid", "Invalid", "Missing SMILES", "Duplicates"], ["total","valid","invalid","missing","duplicates"]): col.metric(label, q.get(key, 0))
    st.subheader("Filter and sort")
    f1, f2, f3, f4 = st.columns(4)
    query = f1.text_input("Search compound")
    status = f2.selectbox("Status", ["All"] + sorted(out["Status"].dropna().unique().tolist()))
    lipinski = f3.selectbox("Lipinski", ["All", "PASS", "FAIL"])
    pains_only = f4.selectbox("PAINS", ["All", "0 alerts", "≥1 alert"])
    filtered = out
    with st.expander("Numeric filters"):
        for colname in ["MW", "LogP", "TPSA", "ESOL LogS", "SA Score"]:
            if colname in filtered.columns:
                vals = pd.to_numeric(filtered[colname], errors="coerce").dropna()
                if not vals.empty and float(vals.min()) != float(vals.max()):
                    lo, hi = float(vals.min()), float(vals.max())
                    chosen_range = st.slider(colname, min_value=lo, max_value=hi, value=(lo, hi))
                    num = pd.to_numeric(filtered[colname], errors="coerce")
                    filtered = filtered[num.between(chosen_range[0], chosen_range[1]) | num.isna()]
    duplicate_mode = st.selectbox("Duplicate handling", ["Keep duplicates", "Remove canonical duplicates"] )
    if duplicate_mode == "Remove canonical duplicates" and "Canonical SMILES" in filtered.columns:
        valid_part = filtered[filtered["Status"] == "Valid"].drop_duplicates(subset=["Canonical SMILES"], keep="first")
        other_part = filtered[filtered["Status"] != "Valid"]
        filtered = pd.concat([valid_part, other_part], ignore_index=True)
    if query: filtered = filtered[filtered["Compound"].astype(str).str.contains(query, case=False, na=False)]
    if status != "All": filtered = filtered[filtered["Status"] == status]
    if lipinski != "All" and "Lipinski" in filtered: filtered = filtered[filtered["Lipinski"] == lipinski]
    if pains_only != "All" and "PAINS" in filtered:
        filtered = filtered[(filtered["PAINS"].fillna(0) == 0) if pains_only == "0 alerts" else (filtered["PAINS"].fillna(0) >= 1)]
    st.dataframe(filtered, use_container_width=True, hide_index=True)
    c1, c2 = st.columns(2)
    c1.download_button("Download filtered CSV", filtered.to_csv(index=False).encode(), "chemiscope_batch.csv", "text/csv", use_container_width=True)
    xbuf = BytesIO()
    with pd.ExcelWriter(xbuf, engine="openpyxl") as writer: filtered.to_excel(writer, index=False, sheet_name="ChemiScope")
    c2.download_button("Download filtered Excel", xbuf.getvalue(), "chemiscope_batch.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", use_container_width=True)
    st.caption("Duplicate count is based on repeated canonical SMILES among valid rows. Rows are retained so you can review them before removal.")
else:
    st.info("Upload a dataset and run the analysis to create a batch table.")

footer(APP_NAME, APP_VERSION)
