from __future__ import annotations

from io import BytesIO, StringIO
from pathlib import Path
import tempfile

import pandas as pd
from rdkit import Chem


def read_uploaded_table(uploaded_file) -> pd.DataFrame:
    name = Path(uploaded_file.name).name
    suffix = Path(name).suffix.lower()
    data = uploaded_file.getvalue()
    if suffix == ".csv":
        return pd.read_csv(BytesIO(data))
    if suffix == ".tsv":
        return pd.read_csv(BytesIO(data), sep="\t")
    if suffix in {".xlsx", ".xlsm"}:
        return pd.read_excel(BytesIO(data))
    if suffix in {".txt", ".smi", ".smiles"}:
        text = data.decode("utf-8", errors="replace")
        rows = []
        for line in StringIO(text):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split()
            if len(parts) == 1:
                rows.append({"SMILES": parts[0], "Compound": f"Compound {len(rows)+1}"})
            else:
                rows.append({"SMILES": parts[-1], "Compound": " ".join(parts[:-1])})
        return pd.DataFrame(rows)
    if suffix == ".sdf":
        with tempfile.NamedTemporaryFile(suffix=".sdf", delete=False) as tmp:
            tmp.write(data)
            tmp_path = tmp.name
        rows = []
        supplier = Chem.SDMolSupplier(tmp_path)
        for i, mol in enumerate(supplier, start=1):
            if mol is None:
                rows.append({"Compound": f"Record {i}", "SMILES": None})
                continue
            name_value = mol.GetProp("_Name") if mol.HasProp("_Name") else f"Record {i}"
            rows.append({"Compound": name_value, "SMILES": Chem.MolToSmiles(mol, isomericSmiles=True)})
        return pd.DataFrame(rows)
    raise ValueError(f"Unsupported file type: {suffix}")
