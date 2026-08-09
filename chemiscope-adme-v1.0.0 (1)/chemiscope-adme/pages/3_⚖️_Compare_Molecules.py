from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st
from rdkit import Chem

from config import APP_NAME, APP_VERSION, EXAMPLES
from core.analysis import analyze_molecule
from structures.structure_2d import mol_to_png
from utils.style import apply_css, footer
from visualization.boiled_egg import boiled_egg_multi
from visualization.comparison import comparison_long_table, property_bar, similarity_matrix

st.set_page_config(page_title=f"Compare Molecules · {APP_NAME}", page_icon="⚖️", layout="wide")
apply_css(); st.title("⚖️ Compare Molecules")

source = st.radio("Source", ["Batch results", "Example molecules"], horizontal=True)
selected = []
if source == "Batch results" and st.session_state.get("batch_results") is not None:
    valid = st.session_state.batch_results[st.session_state.batch_results["Status"] == "Valid"].copy()
    options = valid["Compound"].astype(str).tolist()
    chosen = st.multiselect("Select 2–10 compounds", options, default=options[:min(3, len(options))], max_selections=10)
    for name in chosen:
        row = valid[valid["Compound"].astype(str) == name].iloc[0]
        selected.append((name, row["SMILES"]))
elif source == "Example molecules":
    chosen = st.multiselect("Select 2–10 compounds", list(EXAMPLES), default=["Aspirin", "Ibuprofen", "Caffeine"], max_selections=10)
    selected = [(name, EXAMPLES[name]) for name in chosen]
else:
    st.info("No batch results are available yet. Use Batch Analysis first or choose Example molecules.")

if len(selected) >= 2:
    results = []
    with st.spinner("Comparing molecules..."):
        for name, smiles in selected: results.append(analyze_molecule(smiles, name=name))
    summary_rows = []
    for r in results:
        p, l, s, m = r["physicochemical"], r["lipophilicity"], r["solubility"], r["medicinal_chemistry"]
        summary_rows.append({"Compound": r["metadata"]["compound_name"], "MW": p["molecular_weight"], "LogP": l["crippen_logp"], "TPSA": p["tpsa"], "ESOL LogS": s["predicted_log_s"], "HBD": p["h_bond_donors"], "HBA": p["h_bond_acceptors"], "RB": p["rotatable_bonds"], "SA Score": m["synthetic_accessibility"], "PAINS": m["pains_count"], "Brenk": m["brenk_count"]})
    st.dataframe(pd.DataFrame(summary_rows), hide_index=True, use_container_width=True)
    prop = st.selectbox("Bar plot property", ["MW","LogP","TPSA","ESOL LogS","HBD","HBA","Rotatable Bonds","SA Score"])
    st.plotly_chart(property_bar(results, prop), use_container_width=True)
    points = [{"name": r["metadata"]["compound_name"], "logp": r["lipophilicity"]["crippen_logp"], "tpsa": r["physicochemical"]["tpsa"]} for r in results]
    st.plotly_chart(boiled_egg_multi(points), use_container_width=True)
    sim = similarity_matrix(results)
    st.subheader("Morgan fingerprint Tanimoto similarity")
    st.plotly_chart(px.imshow(sim, text_auto=".2f", zmin=0, zmax=1, aspect="auto"), use_container_width=True)
    st.dataframe(sim, use_container_width=True)
    st.subheader("2D structures")
    cols = st.columns(min(4, len(results)))
    for i, r in enumerate(results):
        with cols[i % len(cols)]:
            st.markdown(f"**{r['metadata']['compound_name']}**")
            st.image(mol_to_png(Chem.MolFromSmiles(r["identity"]["isomeric_smiles"]), (500, 360)), use_container_width=True)
else:
    st.warning("Select at least two compounds.")

footer(APP_NAME, APP_VERSION)
