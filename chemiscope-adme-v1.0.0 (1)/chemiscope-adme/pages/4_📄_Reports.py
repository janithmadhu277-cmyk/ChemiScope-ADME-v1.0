from __future__ import annotations

import streamlit as st
from rdkit import Chem

from config import APP_NAME, APP_VERSION
from reports.export import result_to_csv_bytes, result_to_excel_bytes, result_to_json_bytes
from reports.html_report import generate_html_report
from reports.pdf_report import generate_pdf_report
from structures.structure_2d import mol_to_png, mol_to_svg
from structures.structure_3d import generate_3d
from utils.style import apply_css, footer

st.set_page_config(page_title=f"Reports · {APP_NAME}", page_icon="📄", layout="wide")
apply_css(); st.title("📄 Report Generator")
result = st.session_state.get("current_result")
if not result:
    st.info("Analyze a molecule first. The report page uses the current molecular analysis."); st.stop()
name = result["metadata"]["compound_name"]; mol = Chem.MolFromSmiles(result["identity"]["isomeric_smiles"])
st.write(result["summary"])

c1, c2, c3 = st.columns(3)
c1.download_button("Scientific PDF report", generate_pdf_report(result), f"{name}_ChemiScope_report.pdf", "application/pdf", use_container_width=True)
c2.download_button("HTML report", generate_html_report(result), f"{name}_ChemiScope_report.html", "text/html", use_container_width=True)
c3.download_button("Raw JSON", result_to_json_bytes(result), f"{name}_analysis.json", "application/json", use_container_width=True)
c4, c5, c6 = st.columns(3)
c4.download_button("CSV", result_to_csv_bytes(result), f"{name}_analysis.csv", "text/csv", use_container_width=True)
c5.download_button("Excel", result_to_excel_bytes(result), f"{name}_analysis.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", use_container_width=True)
c6.download_button("2D PNG", mol_to_png(mol), f"{name}_2d.png", "image/png", use_container_width=True)

st.subheader("Structure files")
st.download_button("2D SVG", mol_to_svg(mol).encode(), f"{name}_2d.svg", "image/svg+xml")
try:
    conf = generate_3d(mol)
    a, b, c = st.columns(3); a.download_button("MOL", conf.molblock, f"{name}.mol", "chemical/x-mdl-molfile", use_container_width=True); b.download_button("SDF", conf.sdf, f"{name}.sdf", "chemical/x-mdl-sdfile", use_container_width=True); c.download_button("PDB", conf.pdbblock, f"{name}.pdb", "chemical/x-pdb", use_container_width=True)
except Exception as exc: st.warning(f"3D structure export unavailable: {exc}")
footer(APP_NAME, APP_VERSION)
