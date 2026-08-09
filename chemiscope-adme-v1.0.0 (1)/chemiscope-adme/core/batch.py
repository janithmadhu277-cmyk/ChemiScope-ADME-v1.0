from __future__ import annotations

import pandas as pd
from rdkit import Chem

from core.analysis import analyze_molecule


def analyze_batch(df: pd.DataFrame, smiles_col: str, name_col: str | None = None, id_col: str | None = None) -> tuple[pd.DataFrame, dict]:
    rows = []
    canonical_seen: dict[str, int] = {}
    missing = invalid = duplicates = 0
    for idx, record in df.reset_index(drop=True).iterrows():
        raw = record.get(smiles_col)
        name = str(record.get(name_col)) if name_col and pd.notna(record.get(name_col)) else f"Compound {idx + 1}"
        cid = str(record.get(id_col)) if id_col and pd.notna(record.get(id_col)) else ""
        if pd.isna(raw) or not str(raw).strip():
            missing += 1
            rows.append({"Compound": name, "Compound ID": cid, "SMILES": "", "Status": "Missing SMILES"})
            continue
        smiles = str(raw).strip()
        try:
            result = analyze_molecule(smiles, name, cid)
            canonical = result["identity"]["canonical_smiles"]
            if canonical in canonical_seen:
                duplicates += 1
            canonical_seen[canonical] = canonical_seen.get(canonical, 0) + 1
            p, l, s, a = result["physicochemical"], result["lipophilicity"], result["solubility"], result["pharmacokinetics"]["permeation"]
            d, m = result["druglikeness"], result["medicinal_chemistry"]
            rows.append({
                "Compound": name, "Compound ID": cid, "SMILES": smiles, "Canonical SMILES": canonical,
                "Formula": result["identity"]["formula"], "MW": p["molecular_weight"], "Exact MW": p["exact_molecular_weight"],
                "LogP": l["crippen_logp"], "TPSA": p["tpsa"], "HBA": p["h_bond_acceptors"], "HBD": p["h_bond_donors"],
                "Rotatable Bonds": p["rotatable_bonds"], "Fraction Csp3": p["fraction_csp3"], "ESOL LogS": s["predicted_log_s"],
                "GI Absorption": a["gi_absorption"], "BBB": a["bbb_permeation"],
                "Lipinski": d["Lipinski"]["status"], "Ghose": d["Ghose"]["status"], "Veber": d["Veber"]["status"], "Egan": d["Egan"]["status"], "Muegge": d["Muegge"]["status"],
                "PAINS": m["pains_count"], "Brenk": m["brenk_count"], "SA Score": m["synthetic_accessibility"], "Status": "Valid",
            })
        except Exception:
            invalid += 1
            rows.append({"Compound": name, "Compound ID": cid, "SMILES": smiles, "Status": "Invalid SMILES"})
    out = pd.DataFrame(rows)
    quality = {"total": len(df), "valid": int((out["Status"] == "Valid").sum()) if not out.empty else 0, "invalid": invalid, "missing": missing, "duplicates": duplicates}
    return out, quality
