from rdkit import Chem
from structures.structure_3d import generate_3d


def test_3d_generation():
    conf = generate_3d(Chem.MolFromSmiles("CCO"))
    assert conf.mol.GetNumConformers() == 1
    assert "V2000" in conf.molblock or "V3000" in conf.molblock
    assert "ATOM" in conf.pdbblock or "HETATM" in conf.pdbblock
