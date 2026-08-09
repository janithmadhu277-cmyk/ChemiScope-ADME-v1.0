from __future__ import annotations

from rdkit import Chem
from rdkit.Chem import Descriptors, Lipinski, Crippen, rdMolDescriptors


def core_descriptors(mol: Chem.Mol) -> dict:
    return {
        "MW": float(Descriptors.MolWt(mol)),
        "Exact MW": float(Descriptors.ExactMolWt(mol)),
        "LogP": float(Crippen.MolLogP(mol)),
        "Molar Refractivity": float(Crippen.MolMR(mol)),
        "TPSA": float(rdMolDescriptors.CalcTPSA(mol)),
        "HBA": int(Lipinski.NumHAcceptors(mol)),
        "HBD": int(Lipinski.NumHDonors(mol)),
        "Rotatable Bonds": int(Lipinski.NumRotatableBonds(mol)),
        "Heavy Atoms": int(mol.GetNumHeavyAtoms()),
        "Heteroatoms": int(rdMolDescriptors.CalcNumHeteroatoms(mol)),
        "Ring Count": int(rdMolDescriptors.CalcNumRings(mol)),
        "Aromatic Rings": int(rdMolDescriptors.CalcNumAromaticRings(mol)),
        "Aliphatic Rings": int(rdMolDescriptors.CalcNumAliphaticRings(mol)),
        "Fraction Csp3": float(rdMolDescriptors.CalcFractionCSP3(mol)),
        "Formal Charge": int(Chem.GetFormalCharge(mol)),
        "Valence Electrons": int(Descriptors.NumValenceElectrons(mol)),
    }


def all_rdkit_descriptors(mol: Chem.Mol) -> dict[str, float | int | str | None]:
    values: dict[str, float | int | str | None] = {}
    for name, func in Descriptors._descList:
        try:
            value = func(mol)
            if isinstance(value, (float, int)):
                values[name] = float(value)
            else:
                values[name] = value
        except Exception:
            values[name] = None
    return values
