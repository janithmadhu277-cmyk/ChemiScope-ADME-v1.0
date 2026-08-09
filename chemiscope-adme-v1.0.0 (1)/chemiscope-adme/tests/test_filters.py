from rdkit import Chem
from core.medicinal_chemistry import medicinal_chemistry_analysis


def test_filter_catalogs_and_sa_score():
    mol = Chem.MolFromSmiles("CC(=O)Oc1ccccc1C(=O)O")
    r = medicinal_chemistry_analysis(mol)
    assert isinstance(r["pains_count"], int)
    assert isinstance(r["brenk_count"], int)
    assert r["synthetic_accessibility"] is None or 1 <= r["synthetic_accessibility"] <= 10
