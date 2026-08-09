from __future__ import annotations

import json
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components
from rdkit import Chem

from config import APP_NAME, APP_VERSION, DISCLAIMER, EXAMPLES
from core.analysis import analyze_molecule
from core.pubchem import lookup_pubchem
from core.standardization import standardize_molecule
from core.validation import validate_smiles
from reports.export import result_to_csv_bytes, result_to_excel_bytes, result_to_json_bytes
from reports.pdf_report import generate_pdf_report
from structures.structure_2d import mol_to_png, mol_to_svg
from structures.structure_3d import generate_3d, viewer_html
from utils.style import apply_css, footer
from visualization.boiled_egg import boiled_egg_figure, boiled_egg_png
from visualization.radar import bioavailability_radar, radar_png

st.set_page_config(page_title=f"Molecular Analysis · {APP_NAME}", page_icon="🔬", layout="wide")
apply_css()

@st.cache_data(show_spinner=False)
def cached_analyze(smiles: str, name: str, compound_id: str) -> dict:
    return analyze_molecule(smiles, name=name, compound_id=compound_id)

if "current_smiles" not in st.session_state: st.session_state.current_smiles = EXAMPLES["Aspirin"]
if "current_name" not in st.session_state: st.session_state.current_name = "Aspirin"

st.title("🔬 Molecular Analysis")
with st.form("analysis_input", border=True):
    c1, c2 = st.columns([2, 1])
    with c1:
        smiles = st.text_area("SMILES", value=st.session_state.current_smiles, height=95)
    with c2:
        name = st.text_input("Compound name", value=st.session_state.current_name)
        compound_id = st.text_input("Compound ID (optional)")
    analyze = st.form_submit_button("Analyze Molecule", type="primary", use_container_width=True)

if analyze or st.session_state.get("current_result") is None:
    val = validate_smiles(smiles)
    if not val.valid:
        st.error(val.error); st.stop()
    try:
        result = cached_analyze(smiles.strip(), name.strip() or "Untitled compound", compound_id.strip())
        st.session_state.current_smiles = smiles.strip(); st.session_state.current_name = name.strip() or "Untitled compound"; st.session_state.current_result = result
        st.session_state.pop("current_3d", None)
    except Exception as exc:
        st.error(f"Analysis failed: {exc}"); st.stop()
else:
    result = st.session_state.current_result
    smiles = result["identity"]["input_smiles"]; name = result["metadata"]["compound_name"]

for warning in result.get("validation", {}).get("warnings", []): st.warning(warning)
st.success("✓ Valid molecular structure")

p = result["physicochemical"]; l = result["lipophilicity"]; s = result["solubility"]; pk = result["pharmacokinetics"]["permeation"]; med = result["medicinal_chemistry"]
metric_cols = st.columns(6)
for col, label, value in zip(metric_cols, ["MW", "Crippen LogP", "TPSA", "ESOL LogS", "GI absorption", "BBB"], [f"{p['molecular_weight']:.2f}", f"{l['crippen_logp']:.2f}", f"{p['tpsa']:.2f} Å²", f"{s['predicted_log_s']:.2f}", pk["gi_absorption"], pk["bbb_permeation"]]):
    col.metric(label, value)

tabs = st.tabs(["Overview", "Identity", "2D Structure", "3D Structure", "Physicochemical", "Lipophilicity & Solubility", "ADME", "Drug-Likeness", "Medicinal Chemistry", "Visualizations", "Advanced Descriptors", "Exports"])

with tabs[0]:
    c1, c2 = st.columns([1, 1.2])
    mol = Chem.MolFromSmiles(result["identity"]["isomeric_smiles"])
    with c1: st.image(mol_to_png(mol), caption=name, use_container_width=True)
    with c2:
        st.subheader("Scientific interpretation")
        st.write(result["summary"])
        st.dataframe(pd.DataFrame(result["interpretation"]), use_container_width=True, hide_index=True)
        st.info(DISCLAIMER)

with tabs[1]:
    ident = result["identity"]
    st.dataframe(pd.DataFrame([{"Property": k.replace("_", " ").title(), "Value": v} for k, v in ident.items()]), hide_index=True, use_container_width=True)
    with st.expander("Optional structure standardization preview"):
        st.caption("Standardization is not applied silently. The main result above remains based on your original input.")
        if st.button("Generate standardized parent preview"):
            try:
                std = standardize_molecule(Chem.MolFromSmiles(ident["isomeric_smiles"]))
                std_smiles = Chem.MolToSmiles(std, isomericSmiles=True)
                st.code(std_smiles)
                st.image(mol_to_png(std), use_container_width=False)
            except Exception as exc: st.warning(f"Standardization preview unavailable: {exc}")
    with st.expander("Optional PubChem enrichment (external request)"):
        st.caption("This sends the InChIKey to the public PubChem PUG REST service. Core analysis never requires PubChem.")
        if st.button("Query PubChem"):
            try:
                data = lookup_pubchem(ident["inchikey"], "inchikey")
                st.json(data if data else {"status": "No matching PubChem record returned"})
            except Exception as exc: st.warning(f"PubChem request failed; local analysis remains available. {exc}")

with tabs[2]:
    atom_idx = st.checkbox("Show atom indices")
    png = mol_to_png(mol, atom_indices=atom_idx); svg = mol_to_svg(mol, atom_indices=atom_idx)
    st.image(png, use_container_width=True)
    d1, d2 = st.columns(2)
    d1.download_button("Download 2D PNG", png, file_name=f"{name}_2d.png", mime="image/png", use_container_width=True)
    d2.download_button("Download 2D SVG", svg.encode(), file_name=f"{name}_2d.svg", mime="image/svg+xml", use_container_width=True)

with tabs[3]:
    st.caption("3D conformer generated computationally. Geometry is an estimated conformer and is not an experimentally determined structure.")
    rep = st.selectbox("Representation", ["Stick", "Ball and Stick", "Sphere", "Line"])
    show_h = st.checkbox("Show hydrogens", value=True)
    if st.button("Generate / refresh interactive 3D"):
        try:
            conf = generate_3d(mol)
            st.session_state["current_3d"] = {"molblock": conf.molblock, "pdb": conf.pdbblock, "sdf": conf.sdf, "optimization": conf.optimization}
        except Exception as exc: st.error(str(exc))
    if st.session_state.get("current_3d"):
        three = st.session_state["current_3d"]
        st.info(f"Optimization: {three['optimization']}")
        try: components.html(viewer_html(three["molblock"], style=rep, show_hydrogens=show_h), height=540, scrolling=False)
        except Exception as exc: st.warning(f"Interactive viewer unavailable: {exc}")
        c1, c2, c3 = st.columns(3)
        c1.download_button("Download MOL", three["molblock"], f"{name}.mol", "chemical/x-mdl-molfile", use_container_width=True)
        c2.download_button("Download SDF", three["sdf"], f"{name}.sdf", "chemical/x-mdl-sdfile", use_container_width=True)
        c3.download_button("Download PDB", three["pdb"], f"{name}.pdb", "chemical/x-pdb", use_container_width=True)
    else: st.info("Click **Generate / refresh interactive 3D** to create the conformer.")

with tabs[4]:
    display = {
        "Molecular Weight (g/mol)": p["molecular_weight"], "Exact MW": p["exact_molecular_weight"], "Heavy atoms": p["heavy_atom_count"], "Heteroatoms": p["heteroatom_count"], "Carbon count": p["carbon_count"], "Aromatic heavy atoms": p["aromatic_heavy_atom_count"], "Fraction Csp3": p["fraction_csp3"], "Rotatable bonds": p["rotatable_bonds"], "H-bond acceptors": p["h_bond_acceptors"], "H-bond donors": p["h_bond_donors"], "Rings": p["ring_count"], "Aromatic rings": p["aromatic_ring_count"], "Aliphatic rings": p["aliphatic_ring_count"], "TPSA (Å²)": p["tpsa"], "Molar refractivity": p["molar_refractivity"], "Formal charge": p["formal_charge"], "Valence electrons": p["valence_electrons"]}
    st.dataframe(pd.DataFrame(display.items(), columns=["Property", "Calculated value"]), hide_index=True, use_container_width=True)

with tabs[5]:
    st.subheader("Lipophilicity")
    st.metric("Crippen LogP", f"{l['crippen_logp']:.3f}"); st.caption(l["method"])
    st.subheader("Water solubility — ESOL")
    c1, c2, c3 = st.columns(3); c1.metric("Predicted LogS", f"{s['predicted_log_s']:.3f}"); c2.metric("Molar solubility", f"{s['predicted_mol_l']:.3e} mol/L"); c3.metric("Mass solubility", f"{s['predicted_mg_ml']:.4g} mg/mL")
    st.write(f"**Descriptive class:** {s['qualitative_class']}"); st.code(s["equation"]); st.caption(s["note"])

with tabs[6]:
    st.subheader("Rule/model-derived estimates")
    st.write(f"**GI absorption screen:** {pk['gi_absorption']}")
    st.write(f"**BBB permeation screen:** {pk['bbb_permeation']}")
    st.caption(pk["method"])
    skin = result["pharmacokinetics"]["skin_permeability"]
    st.write(f"**Skin permeability estimate:** log Kp = {skin['log_kp_cm_s']:.3f} log(cm/s) ({skin['log_kp_cm_h']:.3f} log(cm/h))")
    st.code(skin["equation"]); st.caption(skin["interpretation"])
    st.subheader("Machine-learning endpoints")
    rows = [{"Endpoint": k, "Status": v["status"], "Prediction": v["prediction"], "Probability": v["probability"], "Applicability": v["applicability"]} for k, v in result["pharmacokinetics"]["models"].items()]
    st.dataframe(pd.DataFrame(rows), hide_index=True, use_container_width=True)
    st.info("No dummy CYP/P-gp models are shipped. Add validated model files plus metadata in the models/ directory in a future release.")

with tabs[7]:
    rows = []
    for rule, info in result["druglikeness"].items():
        rows.append({"Rule": rule, "Result": "✓ PASS" if info["status"] == "PASS" else "✕ FAIL", "Violations": len(info["violations"]), "Details": "; ".join(info["violations"]) or "None"})
    st.dataframe(pd.DataFrame(rows), hide_index=True, use_container_width=True)
    for rule, info in result["druglikeness"].items():
        with st.expander(f"{rule} criteria"):
            st.json(info["criteria"])
            if rule == "Lipinski": st.caption("The conventional Rule of Five often treats one violation as still compatible with oral-drug-like chemical space; the table reports each violation explicitly.")

with tabs[8]:
    c1, c2, c3 = st.columns(3); c1.metric("PAINS alerts", med["pains_count"]); c2.metric("Brenk alerts", med["brenk_count"]); c3.metric("SA score", "Unavailable" if med["synthetic_accessibility"] is None else f"{med['synthetic_accessibility']:.2f}/10")
    st.write("**Lead-like screen:**", "✓ PASS" if med["lead_likeness"]["status"] == "PASS" else "✕ FAIL")
    st.caption("PAINS alerts flag assay-interference-risk substructures; an alert does not by itself prove inactivity or unsuitability.")
    if med["pains_alerts"]: st.dataframe(pd.DataFrame([{"Alert": a["description"]} for a in med["pains_alerts"]]), hide_index=True)
    if med["brenk_alerts"]: st.dataframe(pd.DataFrame([{"Alert": a["description"]} for a in med["brenk_alerts"]]), hide_index=True)
    st.write("Lead-like violations:", med["lead_likeness"]["violations"] or "None")

with tabs[9]:
    radar, raw = bioavailability_radar(result); st.plotly_chart(radar, use_container_width=True); st.dataframe(pd.DataFrame(raw.items(), columns=["Dimension", "Raw value"]), hide_index=True)
    st.caption("The radar uses transparent ChemiScope desirability transforms. It is conceptually inspired by medicinal-chemistry bioavailability radars and does not copy SwissADME artwork or claim identical calculations.")
    egg = boiled_egg_figure(result, name=name); st.plotly_chart(egg, use_container_width=True)
    st.caption("The regions are approximate ChemiScope guides using Crippen LogP/TPSA, not the exact published WLOGP-based SwissADME BOILED-Egg contours.")
    c1, c2 = st.columns(2); c1.download_button("Download radar PNG", radar_png(result), f"{name}_radar.png", "image/png", use_container_width=True); c2.download_button("Download BOILED-Egg PNG", boiled_egg_png(result, name), f"{name}_boiled_egg.png", "image/png", use_container_width=True)

with tabs[10]:
    adv = pd.DataFrame(result["advanced_descriptors"].items(), columns=["RDKit Descriptor", "Value"])
    search = st.text_input("Search descriptors")
    if search: adv = adv[adv["RDKit Descriptor"].str.contains(search, case=False, na=False)]
    st.dataframe(adv, use_container_width=True, hide_index=True)
    st.download_button("Download all RDKit descriptors CSV", adv.to_csv(index=False).encode(), f"{name}_rdkit_descriptors.csv", "text/csv")

with tabs[11]:
    st.subheader("Molecular data")
    c1, c2, c3, c4 = st.columns(4)
    c1.download_button("CSV", result_to_csv_bytes(result), f"{name}_analysis.csv", "text/csv", use_container_width=True)
    c2.download_button("Excel", result_to_excel_bytes(result), f"{name}_analysis.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", use_container_width=True)
    c3.download_button("JSON", result_to_json_bytes(result), f"{name}_analysis.json", "application/json", use_container_width=True)
    try: pdf = generate_pdf_report(result); c4.download_button("PDF report", pdf, f"{name}_ChemiScope_report.pdf", "application/pdf", use_container_width=True)
    except Exception as exc: c4.warning(f"PDF unavailable: {exc}")
    with st.expander("Show Raw Analysis JSON"):
        st.json(result)

footer(APP_NAME, APP_VERSION)
