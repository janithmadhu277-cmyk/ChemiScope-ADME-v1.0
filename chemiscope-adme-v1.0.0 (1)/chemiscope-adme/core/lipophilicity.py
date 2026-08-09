from __future__ import annotations

from rdkit import Chem
from rdkit.Chem import Crippen


def calculate_lipophilicity(mol: Chem.Mol) -> dict:
    return {
        "crippen_logp": float(Crippen.MolLogP(mol)),
        "molar_refractivity": float(Crippen.MolMR(mol)),
        "method": "RDKit Wildman-Crippen atom-fragment method",
    }
