from __future__ import annotations

import json
import pandas as pd
import streamlit as st

from config import APP_NAME, APP_VERSION, DATA_DIR
from utils.style import apply_css, footer

st.set_page_config(page_title=f"Methods · {APP_NAME}", page_icon="📚", layout="wide")
apply_css(); st.title("📚 Methods & References")
st.warning("ChemiScope ADME is an independent application. It is SwissADME-inspired in presentation and scientific scope, but it does not scrape SwissADME or claim identical predictions.")

methods = [
    ["Molecular identity/descriptors", "RDKit", "Calculated", "SMILES parsing, formula, MW, exact MW, rings, HBA/HBD, rotatable bonds, TPSA, etc.", "Descriptor values depend on RDKit implementation/version."],
    ["LogP", "Wildman-Crippen through RDKit", "Calculated", "Atom-fragment Crippen LogP.", "Not SwissADME iLOGP/XLOGP3/MLOGP/SILICOS-IT."],
    ["Aqueous solubility", "ESOL (Delaney)", "Estimated", "LogS = 0.16 - 0.63 LogP - 0.0062 MW + 0.066 RB - 0.74 AP.", "RDKit descriptors substitute for the original descriptor software; empirical estimate only."],
    ["3D conformer", "RDKit ETKDGv3 + MMFF94/UFF", "Estimated geometry", "Hydrogens added, ETKDG embedding, force-field optimization when available.", "Not an experimental structure or guaranteed global minimum."],
    ["PAINS / Brenk", "RDKit FilterCatalog", "Structural alert", "RDKit-provided filter catalogs.", "Alerts are flags, not proof of assay interference, toxicity or failure."],
    ["Synthetic accessibility", "RDKit-contributed Ertl-Schuffenhauer implementation", "Estimated", "Fragment contribution plus molecular-complexity penalties; 1 easier to 10 harder.", "Retrospective heuristic, not a route-planning engine."],
    ["GI / BBB", "ChemiScope Crippen LogP + TPSA screen", "Rule-derived estimate", "Transparent simple thresholds used for educational screening.", "BOILED-Egg-inspired; not exact SwissADME or a validated patient-level prediction."],
    ["Skin permeability", "Potts-Guy", "Estimated", "log Kp(cm/h) = -2.71 - 0.0061 MW + 0.71 LogP; converted to cm/s.", "Uses Crippen LogP and should be treated as an approximate passive-permeability estimate."],
    ["CYP/P-gp", "Future validated models", "Unavailable", "v1.0 does not ship dummy classifiers.", "Requires endpoint-specific validated models, features and metadata."],
]
st.dataframe(pd.DataFrame(methods, columns=["Property", "Algorithm/model", "Type", "Implementation", "Limitations"]), hide_index=True, use_container_width=True)

with open(DATA_DIR / "references.json", encoding="utf-8") as f: refs = json.load(f)
st.subheader("References encoded in the repository")
st.dataframe(pd.DataFrame(refs.values()), hide_index=True, use_container_width=True)
st.subheader("Calculated vs estimated vs predicted")
st.markdown("**Calculated:** MW, formula, TPSA, HBA/HBD, rotatable bonds, Crippen LogP and related RDKit descriptors.\n\n**Estimated:** ESOL LogS, skin LogKp, 3D conformer geometry and transparent GI/BBB physicochemical screens.\n\n**Predicted (ML):** CYP/P-gp would belong here, but v1.0 reports them unavailable until validated models are supplied.")
footer(APP_NAME, APP_VERSION)
