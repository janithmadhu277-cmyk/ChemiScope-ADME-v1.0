from __future__ import annotations

import math
from rdkit import Chem
from rdkit.Chem import Crippen, Descriptors, Lipinski


def _aromatic_proportion(mol: Chem.Mol) -> float:
    heavy = max(mol.GetNumHeavyAtoms(), 1)
    aromatic = sum(1 for atom in mol.GetAtoms() if atom.GetIsAromatic() and atom.GetAtomicNum() > 1)
    return aromatic / heavy


def solubility_class(log_s: float) -> str:
    # Transparent application categories; these are descriptive bins, not clinical standards.
    if log_s >= -1:
        return "High"
    if log_s >= -2:
        return "Moderate"
    if log_s >= -4:
        return "Low"
    return "Very low"


def calculate_esol(mol: Chem.Mol) -> dict:
    """Original Delaney ESOL equation using RDKit descriptors as proxies."""
    mw = float(Descriptors.MolWt(mol))
    logp = float(Crippen.MolLogP(mol))
    rb = int(Lipinski.NumRotatableBonds(mol))
    ap = float(_aromatic_proportion(mol))
    log_s = 0.16 - 0.63 * logp - 0.0062 * mw + 0.066 * rb - 0.74 * ap
    mol_l = 10.0 ** log_s
    mg_ml = mol_l * mw  # 1 mol/L * g/mol = g/L = mg/mL
    return {
        "model": "ESOL (Delaney, original published coefficients)",
        "predicted_log_s": float(log_s),
        "predicted_mol_l": float(mol_l),
        "predicted_mg_ml": float(mg_ml),
        "qualitative_class": solubility_class(log_s),
        "descriptors": {"logp": logp, "mw": mw, "rotatable_bonds": rb, "aromatic_proportion": ap},
        "equation": "LogS = 0.16 - 0.63*LogP - 0.0062*MW + 0.066*RB - 0.74*AP",
        "note": "RDKit Crippen LogP and RDKit rotatable-bond definitions are used, so this is an open RDKit implementation of the published ESOL equation rather than the original proprietary descriptor stack.",
    }
