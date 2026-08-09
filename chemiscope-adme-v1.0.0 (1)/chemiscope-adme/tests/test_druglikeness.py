from rdkit import Chem
from core.druglikeness import evaluate_druglikeness


def test_druglikeness_returns_all_rules():
    mol = Chem.MolFromSmiles("CC(=O)Oc1ccccc1C(=O)O")
    r = evaluate_druglikeness(mol)
    assert set(r) == {"Lipinski", "Ghose", "Veber", "Egan", "Muegge"}
    assert r["Lipinski"]["status"] == "PASS"
