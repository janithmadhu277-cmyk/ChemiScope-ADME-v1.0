from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional

from rdkit import Chem

from config import MAX_SINGLE_HEAVY_ATOMS

METALS = {
    3, 4, 11, 12, 13, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30,
    31, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 55, 56,
    57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73,
    74, 75, 76, 77, 78, 79, 80, 81, 82, 83,
}


@dataclass
class ValidationResult:
    valid: bool
    mol: Optional[Chem.Mol] = None
    error: Optional[str] = None
    warnings: list[str] = field(default_factory=list)


def validate_smiles(smiles: str) -> ValidationResult:
    """Parse and inspect a SMILES string without silently changing the molecule."""
    if smiles is None or not str(smiles).strip():
        return ValidationResult(False, error="SMILES is empty. Enter a molecular SMILES string.")

    text = str(smiles).strip()
    try:
        mol = Chem.MolFromSmiles(text, sanitize=True)
    except Exception:
        mol = None
    if mol is None:
        return ValidationResult(False, error="The SMILES could not be parsed by RDKit. Check syntax, valence, brackets and ring closures.")

    warnings: list[str] = []
    if "." in text or len(Chem.GetMolFrags(mol)) > 1:
        warnings.append("Disconnected components were detected (for example, a salt/mixture). Calculations are performed on the full input unless you explicitly standardize it.")

    heavy_atoms = mol.GetNumHeavyAtoms()
    if heavy_atoms > MAX_SINGLE_HEAVY_ATOMS:
        warnings.append(f"Large structure: {heavy_atoms} heavy atoms. Some drug-likeness heuristics are not intended for molecules this large.")

    metals = sorted({atom.GetSymbol() for atom in mol.GetAtoms() if atom.GetAtomicNum() in METALS})
    if metals:
        warnings.append("Metal atom(s) detected: " + ", ".join(metals) + ". Several organic drug-like models may be outside their intended domain.")

    formal_charge = Chem.GetFormalCharge(mol)
    if abs(formal_charge) >= 2:
        warnings.append(f"Net formal charge is {formal_charge:+d}; permeability and solubility heuristics may be less reliable.")

    unassigned = [x for x in Chem.FindMolChiralCenters(mol, includeUnassigned=True) if x[1] == "?"]
    if unassigned:
        warnings.append(f"{len(unassigned)} potential stereocenter(s) are unspecified in the input.")

    return ValidationResult(True, mol=mol, warnings=warnings)
