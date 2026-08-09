from __future__ import annotations

from rdkit import Chem
from rdkit.Chem.MolStandardize import rdMolStandardize


def standardize_molecule(mol: Chem.Mol) -> Chem.Mol:
    """Return a standardized parent molecule. This must be opt-in in the UI."""
    working = Chem.Mol(mol)
    working = rdMolStandardize.Cleanup(working)
    parent = rdMolStandardize.FragmentParent(working)
    uncharger = rdMolStandardize.Uncharger()
    parent = uncharger.uncharge(parent)
    Chem.SanitizeMol(parent)
    return parent
