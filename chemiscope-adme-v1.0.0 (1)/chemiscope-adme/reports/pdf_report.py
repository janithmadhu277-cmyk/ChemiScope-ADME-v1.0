from __future__ import annotations

from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak

from rdkit import Chem
from structures.structure_2d import mol_to_png
from visualization.radar import radar_png
from visualization.boiled_egg import boiled_egg_png


def _table(data, widths=None):
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0F766E")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#CBD5E1")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("FONTSIZE", (0, 0), (-1, -1), 8.5),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
        ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ]))
    return t


def generate_pdf_report(result: dict) -> bytes:
    buf = BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=A4, rightMargin=16*mm, leftMargin=16*mm, topMargin=15*mm, bottomMargin=15*mm)
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="CenterTitle", parent=styles["Title"], alignment=TA_CENTER, textColor=colors.HexColor("#0F766E")))
    story = [Paragraph("ChemiScope ADME", styles["CenterTitle"]), Paragraph("Computational Molecular Analysis Report", styles["Heading2"]), Spacer(1, 6)]
    name = result["metadata"]["compound_name"]
    story += [Paragraph(f"<b>Compound:</b> {name}", styles["BodyText"]), Paragraph(f"<b>Input SMILES:</b> {result['identity']['input_smiles']}", styles["BodyText"]), Spacer(1, 8)]

    mol = Chem.MolFromSmiles(result["identity"]["isomeric_smiles"])
    if mol is not None:
        img = Image(BytesIO(mol_to_png(mol, (900, 600))), width=95*mm, height=63*mm)
        story.append(img); story.append(Spacer(1, 8))

    story.append(Paragraph("Molecular identity", styles["Heading2"]))
    identity_rows = [["Property", "Value"], ["Formula", result["identity"]["formula"]], ["Canonical SMILES", result["identity"]["canonical_smiles"]], ["Isomeric SMILES", result["identity"]["isomeric_smiles"]], ["InChIKey", result["identity"]["inchikey"]], ["Formal charge", str(result["identity"]["formal_charge"])]]
    story.append(_table(identity_rows, [45*mm, 125*mm])); story.append(Spacer(1, 10))

    p = result["physicochemical"]
    phys_rows = [["Property", "Value"], ["Molecular weight", f"{p['molecular_weight']:.3f} g/mol"], ["Exact molecular weight", f"{p['exact_molecular_weight']:.3f}"], ["Crippen LogP", f"{result['lipophilicity']['crippen_logp']:.3f}"], ["TPSA", f"{p['tpsa']:.3f} Å²"], ["HBA / HBD", f"{p['h_bond_acceptors']} / {p['h_bond_donors']}"], ["Rotatable bonds", str(p['rotatable_bonds'])], ["Fraction Csp3", f"{p['fraction_csp3']:.3f}"], ["ESOL LogS", f"{result['solubility']['predicted_log_s']:.3f}"], ["ESOL solubility", f"{result['solubility']['predicted_mg_ml']:.4g} mg/mL"]]
    story.append(Paragraph("Physicochemical and solubility profile", styles["Heading2"])); story.append(_table(phys_rows, [60*mm, 110*mm])); story.append(Spacer(1, 10))

    drows = [["Rule", "Result", "Violations"]]
    for rule, info in result["druglikeness"].items(): drows.append([rule, info["status"], "; ".join(info["violations"]) or "0"])
    story.append(Paragraph("Drug-likeness", styles["Heading2"])); story.append(_table(drows, [35*mm, 30*mm, 105*mm])); story.append(Spacer(1, 10))

    m = result["medicinal_chemistry"]
    med_rows = [["Assessment", "Result"], ["PAINS alerts", str(m["pains_count"])], ["Brenk alerts", str(m["brenk_count"])], ["Lead-like screen", m["lead_likeness"]["status"]], ["Synthetic accessibility", "Unavailable" if m["synthetic_accessibility"] is None else f"{m['synthetic_accessibility']:.2f} / 10"]]
    story.append(Paragraph("Medicinal chemistry", styles["Heading2"])); story.append(_table(med_rows, [60*mm, 110*mm])); story.append(PageBreak())

    story.append(Paragraph("Bioavailability radar", styles["Heading2"])); story.append(Image(BytesIO(radar_png(result)), width=105*mm, height=105*mm)); story.append(Spacer(1, 8))
    story.append(Paragraph("BOILED-Egg-inspired visualization", styles["Heading2"])); story.append(Image(BytesIO(boiled_egg_png(result, name)), width=130*mm, height=93*mm)); story.append(Spacer(1, 8))
    story.append(Paragraph("Scientific interpretation", styles["Heading2"])); story.append(Paragraph(result["summary"], styles["BodyText"])); story.append(Spacer(1, 8))
    story.append(Paragraph("Methods and limitations", styles["Heading2"]));
    story.append(Paragraph("Molecular descriptors are calculated with RDKit. LogP uses the Wildman-Crippen implementation. ESOL uses Delaney's published coefficients with RDKit descriptors. 3D conformers, when generated in the application, use ETKDG followed by MMFF94 or UFF where possible. PAINS and Brenk screening uses RDKit FilterCatalog. The permeability map and GI/BBB labels are ChemiScope physicochemical screening heuristics and are not an exact reproduction of SwissADME.", styles["BodyText"]))
    story.append(Spacer(1, 8)); story.append(Paragraph("Disclaimer", styles["Heading2"])); story.append(Paragraph("This report contains computational estimates for research and educational use. It does not establish clinical safety, efficacy, toxicity, pharmacokinetics, bioavailability or synthetic feasibility.", styles["BodyText"]))
    story.append(Spacer(1, 8)); story.append(Paragraph(f"Reproducibility: ChemiScope ADME v{result['metadata']['application_version']} · RDKit {result['metadata']['rdkit_version']} · Python {result['metadata']['python_version']} · Analysis UTC {result['metadata']['analysis_utc']}", styles["BodyText"]))
    doc.build(story)
    return buf.getvalue()
