from __future__ import annotations

import os
import sys
from functools import lru_cache

from rdkit import Chem, RDConfig
from rdkit.Chem import Crippen, Descriptors, Lipinski
from rdkit.Chem.FilterCatalog import FilterCatalog, FilterCatalogParams


@lru_cache(maxsize=4)
def _catalog(kind: str) -> FilterCatalog:
    params = FilterCatalogParams()
    if kind == "PAINS":
        params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS)
    elif kind == "BRENK":
        params.AddCatalog(FilterCatalogParams.FilterCatalogs.BRENK)
    else:
        raise ValueError(kind)
    return FilterCatalog(params)


def _alerts(mol: Chem.Mol, kind: str) -> list[dict]:
    matches = _catalog(kind).GetMatches(mol)
    out = []
    for entry in matches:
        props = {name: entry.GetProp(name) for name in entry.GetPropList()}
        out.append({"description": entry.GetDescription(), "properties": props})
    return out


def synthetic_accessibility(mol: Chem.Mol) -> float | None:
    try:
        sa_path = os.path.join(RDConfig.RDContribDir, "SA_Score")
        if sa_path not in sys.path:
            sys.path.append(sa_path)
        import sascorer
        return float(sascorer.calculateScore(mol))
    except Exception:
        return None


def lead_likeness(mol: Chem.Mol) -> dict:
    mw = float(Descriptors.MolWt(mol))
    logp = float(Crippen.MolLogP(mol))
    rb = int(Lipinski.NumRotatableBonds(mol))
    violations = []
    if not (250 <= mw <= 350): violations.append("MW outside 250–350 g/mol")
    if logp > 3.5: violations.append("LogP > 3.5")
    if rb > 7: violations.append("Rotatable bonds > 7")
    return {"status": "PASS" if not violations else "FAIL", "violations": violations, "criteria": "Practical lead-like screen: MW 250–350, LogP≤3.5, RB≤7"}


def medicinal_chemistry_analysis(mol: Chem.Mol) -> dict:
    pains = _alerts(mol, "PAINS")
    brenk = _alerts(mol, "BRENK")
    sa = synthetic_accessibility(mol)
    return {
        "pains_count": len(pains),
        "pains_alerts": pains,
        "brenk_count": len(brenk),
        "brenk_alerts": brenk,
        "lead_likeness": lead_likeness(mol),
        "synthetic_accessibility": sa,
        "sa_interpretation": None if sa is None else ("Lower predicted synthetic complexity" if sa < 4 else "Moderate predicted synthetic complexity" if sa < 7 else "Higher predicted synthetic complexity"),
    }
