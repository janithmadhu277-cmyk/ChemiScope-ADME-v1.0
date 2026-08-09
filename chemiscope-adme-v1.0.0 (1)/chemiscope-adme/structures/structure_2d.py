from __future__ import annotations

from io import BytesIO
from rdkit import Chem
from rdkit.Chem import Draw, rdDepictor


def mol_to_png(mol: Chem.Mol, size: tuple[int, int] = (700, 500), atom_indices: bool = False) -> bytes:
    working = Chem.Mol(mol)
    rdDepictor.Compute2DCoords(working)
    options = Draw.MolDrawOptions()
    options.addAtomIndices = atom_indices
    image = Draw.MolToImage(working, size=size, options=options)
    buf = BytesIO()
    image.save(buf, format="PNG")
    return buf.getvalue()


def mol_to_svg(mol: Chem.Mol, size: tuple[int, int] = (700, 500), atom_indices: bool = False) -> str:
    working = Chem.Mol(mol)
    rdDepictor.Compute2DCoords(working)
    drawer = Draw.MolDraw2DSVG(*size)
    drawer.drawOptions().addAtomIndices = atom_indices
    drawer.DrawMolecule(working)
    drawer.FinishDrawing()
    return drawer.GetDrawingText()
