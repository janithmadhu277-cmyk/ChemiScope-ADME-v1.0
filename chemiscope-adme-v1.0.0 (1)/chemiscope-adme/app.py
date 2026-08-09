from __future__ import annotations

import streamlit as st

from config import APP_NAME, APP_VERSION, APP_SUBTITLE, DISCLAIMER, EXAMPLES
from core.analysis import analyze_molecule
from core.validation import validate_smiles
from utils.style import apply_css, footer

st.set_page_config(page_title=APP_NAME, page_icon="🧪", layout="wide", initial_sidebar_state="expanded")
apply_css()

for key, default in {"current_smiles": EXAMPLES["Aspirin"], "current_name": "Aspirin", "current_result": None, "batch_results": None}.items():
    if key not in st.session_state:
        st.session_state[key] = default

with st.sidebar:
    st.title("🧪 ChemiScope ADME")
    st.caption(f"Version {APP_VERSION}")
    st.info("Use the pages above/below in Streamlit navigation for molecular, batch, comparison and report workflows.")

st.markdown(f"<div class='hero'><h1>🧪 {APP_NAME}</h1><p><b>{APP_SUBTITLE}</b></p><p>Enter a SMILES string to calculate molecular descriptors, generate 2D/3D structures, estimate ESOL solubility, screen drug-likeness and medicinal-chemistry alerts, and export a reproducible report.</p></div>", unsafe_allow_html=True)

left, right = st.columns([2.2, 1])
with left:
    st.subheader("Quick molecular analysis")
    example = st.selectbox("Load an example", ["Custom"] + list(EXAMPLES), index=1)
    default_name = st.session_state.current_name if example == "Custom" else example
    default_smiles = st.session_state.current_smiles if example == "Custom" else EXAMPLES[example]
    name = st.text_input("Compound name (optional)", value=default_name)
    smiles = st.text_area("SMILES", value=default_smiles, height=100, help="Core analysis is performed locally. Optional PubChem lookup is only called from the Molecular Analysis page when you request it.")
    if st.button("🔬 Analyze Molecule", type="primary", use_container_width=True):
        validation = validate_smiles(smiles)
        if not validation.valid:
            st.error(validation.error)
        else:
            try:
                with st.spinner("Calculating molecular profile..."):
                    result = analyze_molecule(smiles, name=name)
                st.session_state.current_smiles = smiles
                st.session_state.current_name = name or "Untitled compound"
                st.session_state.current_result = result
                st.success("✓ Valid molecular structure — analysis complete.")
                st.switch_page("pages/1_🔬_Molecular_Analysis.py")
            except Exception as exc:
                st.error(f"Analysis could not be completed: {exc}")

with right:
    st.subheader("Quick start")
    st.markdown("1. Enter or load a SMILES.\n2. Click **Analyze Molecule**.\n3. Inspect calculated vs estimated results.\n4. Generate the interactive 3D conformer if needed.\n5. Export CSV, Excel, JSON or PDF.")
    st.warning(DISCLAIMER)

st.subheader("What version 1.0 includes")
cols = st.columns(4)
features = [
    ("🧬 Identity & descriptors", "Canonical/isomeric SMILES, InChI/InChIKey, formula, RDKit descriptors."),
    ("🖼️ 2D & interactive 3D", "RDKit 2D drawing plus ETKDG conformer and py3Dmol viewer."),
    ("💧 Physicochemical & ESOL", "Crippen LogP, TPSA, H-bonding, flexibility and Delaney ESOL."),
    ("💊 Drug-likeness", "Lipinski, Ghose, Veber, Egan and Muegge rule screens."),
]
for col, (title, text) in zip(cols, features):
    with col:
        st.markdown(f"<div class='soft-card'><h4>{title}</h4><p>{text}</p></div>", unsafe_allow_html=True)
cols2 = st.columns(4)
features2 = [
    ("🚨 Medicinal chemistry", "PAINS and Brenk FilterCatalog alerts, lead-like screen and SA score."),
    ("🥚 ADME visualization", "BOILED-Egg-inspired physicochemical map with transparent limitations."),
    ("📊 Batch & comparison", "Upload datasets, detect invalid/duplicate SMILES, compare 2–10 molecules."),
    ("📄 Reproducible reports", "PDF/HTML/CSV/Excel/JSON with software and RDKit version metadata."),
]
for col, (title, text) in zip(cols2, features2):
    with col:
        st.markdown(f"<div class='soft-card'><h4>{title}</h4><p>{text}</p></div>", unsafe_allow_html=True)

st.info("CYP450 and P-gp predictions are intentionally not fabricated. Their architecture is included, but v1.0 displays **Model unavailable** until validated model files and metadata are supplied.")
footer(APP_NAME, APP_VERSION)
