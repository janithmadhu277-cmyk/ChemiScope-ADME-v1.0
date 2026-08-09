from __future__ import annotations

import streamlit as st
from config import APP_NAME, APP_VERSION, APP_SUBTITLE, DISCLAIMER
from utils.style import apply_css, footer

st.set_page_config(page_title=f"About · {APP_NAME}", page_icon="ℹ️", layout="wide")
apply_css(); st.title(f"ℹ️ About {APP_NAME}")
st.subheader(APP_SUBTITLE)
st.write("ChemiScope ADME v1.0 is a modular open research/education application for molecular characterization, physicochemical analysis, drug-likeness screening, medicinal-chemistry alerts, structure visualization, batch analysis, comparison and reproducible reporting.")
st.info("Privacy by default: molecular calculations run inside the Streamlit application. No structure is sent to an external service unless you explicitly press the optional PubChem lookup button.")
st.warning(DISCLAIMER)
st.markdown("### Scientific integrity\n- No SwissADME scraping.\n- No fabricated CYP/P-gp models.\n- Calculated, estimated and ML-predicted values are labeled separately.\n- Reports include application, RDKit and Python versions.\n- Structural alerts and drug-likeness rules are screening aids, not clinical conclusions.")
st.markdown("### Future-ready modules\nValidated ADMET/QSAR models, applicability-domain analysis, substructure search, larger fingerprint workflows, docking and target-prediction modules can be added without changing the core result structure.")
footer(APP_NAME, APP_VERSION)
