from __future__ import annotations

from rdkit import Chem
from rdkit.Chem import Crippen, Descriptors, Lipinski, rdMolDescriptors


def _result(name: str, violations: list[str], criteria: dict) -> dict:
    return {"name": name, "status": "PASS" if not violations else "FAIL", "violations": violations, "criteria": criteria}


def evaluate_druglikeness(mol: Chem.Mol) -> dict:
    mw = float(Descriptors.MolWt(mol))
    logp = float(Crippen.MolLogP(mol))
    mr = float(Crippen.MolMR(mol))
    hba = int(Lipinski.NumHAcceptors(mol))
    hbd = int(Lipinski.NumHDonors(mol))
    rb = int(Lipinski.NumRotatableBonds(mol))
    tpsa = float(rdMolDescriptors.CalcTPSA(mol))
    rings = int(rdMolDescriptors.CalcNumRings(mol))
    atoms = int(mol.GetNumHeavyAtoms())
    carbon = sum(1 for atom in mol.GetAtoms() if atom.GetAtomicNum() == 6)
    hetero = int(rdMolDescriptors.CalcNumHeteroatoms(mol))

    lipinski_v = []
    if mw > 500: lipinski_v.append("MW > 500 g/mol")
    if logp > 5: lipinski_v.append("LogP > 5")
    if hbd > 5: lipinski_v.append("HBD > 5")
    if hba > 10: lipinski_v.append("HBA > 10")
    lipinski = _result("Lipinski", lipinski_v, {"MW≤500": mw <= 500, "LogP≤5": logp <= 5, "HBD≤5": hbd <= 5, "HBA≤10": hba <= 10})
    lipinski["ro5_acceptable"] = len(lipinski_v) <= 1

    ghose_v = []
    if not (160 <= mw <= 480): ghose_v.append("MW outside 160–480 g/mol")
    if not (-0.4 <= logp <= 5.6): ghose_v.append("LogP outside -0.4–5.6")
    if not (20 <= atoms <= 70): ghose_v.append("Heavy atom count outside 20–70")
    if not (40 <= mr <= 130): ghose_v.append("Molar refractivity outside 40–130")

    veber_v = []
    if rb > 10: veber_v.append("Rotatable bonds > 10")
    if tpsa > 140: veber_v.append("TPSA > 140 Å²")

    egan_v = []
    if logp > 5.88: egan_v.append("LogP > 5.88")
    if tpsa > 131.6: egan_v.append("TPSA > 131.6 Å²")

    muegge_v = []
    checks = [
        (200 <= mw <= 600, "MW outside 200–600 g/mol"),
        (-2 <= logp <= 5, "LogP outside -2–5"),
        (tpsa <= 150, "TPSA > 150 Å²"),
        (rings <= 7, "Ring count > 7"),
        (carbon >= 5, "Carbon count < 5"),
        (hetero >= 2, "Heteroatom count < 2"),
        (rb <= 15, "Rotatable bonds > 15"),
        (hba <= 10, "HBA > 10"),
        (hbd <= 5, "HBD > 5"),
    ]
    for ok, message in checks:
        if not ok: muegge_v.append(message)

    return {
        "Lipinski": lipinski,
        "Ghose": _result("Ghose", ghose_v, {"MW 160–480": 160 <= mw <= 480, "LogP -0.4–5.6": -0.4 <= logp <= 5.6, "Heavy atoms 20–70": 20 <= atoms <= 70, "MR 40–130": 40 <= mr <= 130}),
        "Veber": _result("Veber", veber_v, {"Rotatable bonds≤10": rb <= 10, "TPSA≤140": tpsa <= 140}),
        "Egan": _result("Egan", egan_v, {"LogP≤5.88": logp <= 5.88, "TPSA≤131.6": tpsa <= 131.6}),
        "Muegge": _result("Muegge", muegge_v, {"MW 200–600": 200 <= mw <= 600, "LogP -2–5": -2 <= logp <= 5, "TPSA≤150": tpsa <= 150, "Rings≤7": rings <= 7, "C≥5": carbon >= 5, "Heteroatoms≥2": hetero >= 2, "RB≤15": rb <= 15, "HBA≤10": hba <= 10, "HBD≤5": hbd <= 5}),
    }
