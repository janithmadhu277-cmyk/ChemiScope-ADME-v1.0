from __future__ import annotations

from dataclasses import dataclass

from rdkit import Chem
from rdkit.Chem import AllChem


@dataclass
class ConformerResult:
    mol: Chem.Mol
    optimization: str
    molblock: str
    pdbblock: str
    sdf: str


def generate_3d(mol: Chem.Mol, random_seed: int = 0xF00D) -> ConformerResult:
    mol3d = Chem.AddHs(Chem.Mol(mol))
    params = AllChem.ETKDGv3()
    params.randomSeed = int(random_seed)
    code = AllChem.EmbedMolecule(mol3d, params)
    if code != 0:
        params.useRandomCoords = True
        code = AllChem.EmbedMolecule(mol3d, params)
    if code != 0:
        raise RuntimeError("RDKit could not generate a 3D conformer for this molecule.")

    optimization = "Embedded only"
    try:
        if AllChem.MMFFHasAllMoleculeParams(mol3d):
            AllChem.MMFFOptimizeMolecule(mol3d, maxIters=500)
            optimization = "MMFF94"
        else:
            AllChem.UFFOptimizeMolecule(mol3d, maxIters=500)
            optimization = "UFF"
    except Exception:
        optimization = "Embedding succeeded; force-field optimization did not converge"

    molblock = Chem.MolToMolBlock(mol3d)
    pdbblock = Chem.MolToPDBBlock(mol3d)
    return ConformerResult(mol3d, optimization, molblock, pdbblock, molblock + "\n$$$$\n")


def viewer_html(molblock: str, style: str = "stick", background: str = "white", show_hydrogens: bool = True) -> str:
    import py3Dmol

    view = py3Dmol.view(width=800, height=520)
    view.addModel(molblock, "mol")
    style_map = {
        "stick": {"stick": {}},
        "ball and stick": {"stick": {}, "sphere": {"scale": 0.28}},
        "sphere": {"sphere": {}},
        "line": {"line": {}},
    }
    view.setStyle({}, style_map.get(style.lower(), {"stick": {}}))
    if not show_hydrogens:
        view.setStyle({"elem": "H"}, {})
    view.setBackgroundColor(background)
    view.zoomTo()
    return view._make_html()
