from rdkit import Chem
from core.physicochemical import calculate_physicochemical_properties
from core.lipophilicity import calculate_lipophilicity


def test_aspirin_core_descriptors():
    mol = Chem.MolFromSmiles("CC(=O)Oc1ccccc1C(=O)O")
    p = calculate_physicochemical_properties(mol)
    l = calculate_lipophilicity(mol)
    assert abs(p["molecular_weight"] - 180.159) < 0.02
    assert abs(p["tpsa"] - 63.60) < 0.05
    assert p["h_bond_acceptors"] == 3
    assert p["h_bond_donors"] == 1
    assert abs(l["crippen_logp"] - 1.3101) < 0.02
