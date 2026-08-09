from __future__ import annotations

import math
from typing import Any

from rdkit import Chem
from rdkit.Chem import Crippen, Descriptors, rdMolDescriptors

from config import MODELS_DIR


def rule_based_permeation(mol: Chem.Mol) -> dict:
    """Transparent screening heuristics; not an exact reproduction of SwissADME BOILED-Egg."""
    logp = float(Crippen.MolLogP(mol))
    tpsa = float(rdMolDescriptors.CalcTPSA(mol))
    gi = "High" if (tpsa <= 140 and -2 <= logp <= 6) else "Low"
    bbb = "Yes" if (tpsa <= 90 and 0 <= logp <= 4) else "No"
    return {
        "gi_absorption": gi,
        "bbb_permeation": bbb,
        "descriptor_logp": logp,
        "tpsa": tpsa,
        "method": "ChemiScope transparent physicochemical screening heuristic (Crippen LogP + TPSA); BOILED-Egg-inspired, not identical to the published SwissADME implementation.",
    }


def skin_permeability(mol: Chem.Mol) -> dict:
    """Potts-Guy relationship. Equation yields log10 Kp in cm/h; convert to cm/s."""
    mw = float(Descriptors.MolWt(mol))
    logp = float(Crippen.MolLogP(mol))
    log_kp_cm_h = -2.71 - 0.0061 * mw + 0.71 * logp
    log_kp_cm_s = log_kp_cm_h - math.log10(3600.0)
    return {
        "log_kp_cm_h": float(log_kp_cm_h),
        "log_kp_cm_s": float(log_kp_cm_s),
        "method": "Potts-Guy relationship using RDKit Crippen LogP",
        "equation": "log Kp(cm/h) = -2.71 - 0.0061*MW + 0.71*LogP",
        "interpretation": "More-negative values generally indicate lower predicted passive skin permeability.",
    }


def _model_status(endpoint_dir: str) -> dict[str, Any]:
    folder = MODELS_DIR / endpoint_dir
    model_path = folder / "model.pkl"
    meta_path = folder / "metadata.json"
    if not model_path.exists() or not meta_path.exists():
        return {"status": "Model unavailable", "prediction": None, "probability": None, "applicability": None}
    return {"status": "Installed but not executed in v1 generic loader", "prediction": None, "probability": None, "applicability": None}


def adme_model_availability() -> dict:
    return {
        "P-gp": _model_status("pgp"),
        "CYP1A2": _model_status("cyp1a2"),
        "CYP2C19": _model_status("cyp2c19"),
        "CYP2C9": _model_status("cyp2c9"),
        "CYP2D6": _model_status("cyp2d6"),
        "CYP3A4": _model_status("cyp3a4"),
    }
