from __future__ import annotations

from datetime import datetime, timezone
import platform

import rdkit
from rdkit import Chem

from config import APP_VERSION
from core.descriptors import all_rdkit_descriptors
from core.druglikeness import evaluate_druglikeness
from core.interpretation import overall_summary, property_interpretations
from core.lipophilicity import calculate_lipophilicity
from core.medicinal_chemistry import medicinal_chemistry_analysis
from core.molecule import molecular_identity
from core.pharmacokinetics import adme_model_availability, rule_based_permeation, skin_permeability
from core.physicochemical import calculate_physicochemical_properties
from core.solubility import calculate_esol
from core.validation import validate_smiles
from utils.logging_config import get_logger

logger = get_logger("chemiscope.analysis")


def analyze_molecule(smiles: str, name: str | None = None, compound_id: str | None = None) -> dict:
    logger.info("Molecular analysis requested")
    validation = validate_smiles(smiles)
    if not validation.valid or validation.mol is None:
        logger.warning("Molecular analysis rejected: invalid SMILES")
        raise ValueError(validation.error or "Invalid SMILES")
    mol = validation.mol
    result = {
        "identity": molecular_identity(mol, smiles),
        "physicochemical": calculate_physicochemical_properties(mol),
        "lipophilicity": calculate_lipophilicity(mol),
        "solubility": calculate_esol(mol),
        "pharmacokinetics": {
            "permeation": rule_based_permeation(mol),
            "skin_permeability": skin_permeability(mol),
            "models": adme_model_availability(),
        },
        "druglikeness": evaluate_druglikeness(mol),
        "medicinal_chemistry": medicinal_chemistry_analysis(mol),
        "advanced_descriptors": all_rdkit_descriptors(mol),
        "validation": {"warnings": validation.warnings},
        "metadata": {
            "compound_name": name or "Untitled compound",
            "compound_id": compound_id or "",
            "application_version": APP_VERSION,
            "rdkit_version": rdkit.__version__,
            "python_version": platform.python_version(),
            "analysis_utc": datetime.now(timezone.utc).isoformat(),
        },
    }
    result["interpretation"] = property_interpretations(result)
    result["summary"] = overall_summary(result)
    return result
