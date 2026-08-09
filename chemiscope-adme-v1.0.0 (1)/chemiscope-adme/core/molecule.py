from __future__ import annotations

from rdkit import Chem
from rdkit.Chem import Descriptors, rdMolDescriptors


def molecular_identity(mol: Chem.Mol, input_smiles: str) -> dict:
    canonical = Chem.MolToSmiles(mol, canonical=True, isomericSmiles=False)
    isomeric = Chem.MolToSmiles(mol, canonical=True, isomericSmiles=True)
    try:
        inchi = Chem.MolToInchi(mol)
        inchikey = Chem.InchiToInchiKey(inchi) if inchi else ""
    except Exception:
        inchi, inchikey = "", ""

    aromatic_atoms = sum(1 for atom in mol.GetAtoms() if atom.GetIsAromatic())
    carbon_count = sum(1 for atom in mol.GetAtoms() if atom.GetAtomicNum() == 6)
    stereo = Chem.FindMolChiralCenters(mol, includeUnassigned=True, useLegacyImplementation=False)
    return {
        "input_smiles": input_smiles,
        "canonical_smiles": canonical,
        "isomeric_smiles": isomeric,
        "smarts": Chem.MolToSmarts(mol),
        "inchi": inchi,
        "inchikey": inchikey,
        "formula": rdMolDescriptors.CalcMolFormula(mol),
        "molecular_weight": float(Descriptors.MolWt(mol)),
        "exact_molecular_weight": float(Descriptors.ExactMolWt(mol)),
        "formal_charge": int(Chem.GetFormalCharge(mol)),
        "atoms": int(mol.GetNumAtoms()),
        "heavy_atoms": int(mol.GetNumHeavyAtoms()),
        "heteroatoms": int(rdMolDescriptors.CalcNumHeteroatoms(mol)),
        "carbon_count": int(carbon_count),
        "bonds": int(mol.GetNumBonds()),
        "rings": int(rdMolDescriptors.CalcNumRings(mol)),
        "aromatic_rings": int(rdMolDescriptors.CalcNumAromaticRings(mol)),
        "aliphatic_rings": int(rdMolDescriptors.CalcNumAliphaticRings(mol)),
        "aromatic_heavy_atoms": int(aromatic_atoms),
        "fraction_csp3": float(rdMolDescriptors.CalcFractionCSP3(mol)),
        "stereocenters": int(len(stereo)),
        "unspecified_stereocenters": int(sum(1 for _, label in stereo if label == "?")),
    }
