from rdkit import Chem
from core.solubility import calculate_esol


def test_esol_matches_published_equation_with_rdkit_inputs():
    mol = Chem.MolFromSmiles("CC(=O)Oc1ccccc1C(=O)O")
    r = calculate_esol(mol)
    d = r["descriptors"]
    expected = 0.16 - 0.63*d["logp"] - 0.0062*d["mw"] + 0.066*d["rotatable_bonds"] - 0.74*d["aromatic_proportion"]
    assert abs(r["predicted_log_s"] - expected) < 1e-12
    assert r["predicted_mol_l"] > 0
    assert r["predicted_mg_ml"] > 0
