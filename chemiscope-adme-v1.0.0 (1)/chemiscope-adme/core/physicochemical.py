from __future__ import annotations

from rdkit import Chem
from rdkit.Chem import Crippen, Descriptors, Lipinski, rdMolDescriptors


def calculate_physicochemical_properties(mol: Chem.Mol) -> dict:
    carbon_count = sum(1 for atom in mol.GetAtoms() if atom.GetAtomicNum() == 6)
    aromatic_heavy = sum(1 for atom in mol.GetAtoms() if atom.GetIsAromatic() and atom.GetAtomicNum() > 1)
    return {
        "molecular_weight": float(Descriptors.MolWt(mol)),
        "exact_molecular_weight": float(Descriptors.ExactMolWt(mol)),
        "heavy_atom_count": int(mol.GetNumHeavyAtoms()),
        "heteroatom_count": int(rdMolDescriptors.CalcNumHeteroatoms(mol)),
        "carbon_count": int(carbon_count),
        "aromatic_heavy_atom_count": int(aromatic_heavy),
        "fraction_csp3": float(rdMolDescriptors.CalcFractionCSP3(mol)),
        "rotatable_bonds": int(Lipinski.NumRotatableBonds(mol)),
        "h_bond_acceptors": int(Lipinski.NumHAcceptors(mol)),
        "h_bond_donors": int(Lipinski.NumHDonors(mol)),
        "ring_count": int(rdMolDescriptors.CalcNumRings(mol)),
        "aromatic_ring_count": int(rdMolDescriptors.CalcNumAromaticRings(mol)),
        "aliphatic_ring_count": int(rdMolDescriptors.CalcNumAliphaticRings(mol)),
        "tpsa": float(rdMolDescriptors.CalcTPSA(mol)),
        "molar_refractivity": float(Crippen.MolMR(mol)),
        "formal_charge": int(Chem.GetFormalCharge(mol)),
        "valence_electrons": int(Descriptors.NumValenceElectrons(mol)),
    }
