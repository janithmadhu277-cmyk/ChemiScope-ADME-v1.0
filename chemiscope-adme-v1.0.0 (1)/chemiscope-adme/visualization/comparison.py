from __future__ import annotations

import pandas as pd
import plotly.express as px
from rdkit import Chem, DataStructs
from rdkit.Chem import rdFingerprintGenerator


def comparison_long_table(results: list[dict]) -> pd.DataFrame:
    rows = []
    for r in results:
        name = r["metadata"]["compound_name"]
        p, l, s, m = r["physicochemical"], r["lipophilicity"], r["solubility"], r["medicinal_chemistry"]
        vals = {"MW": p["molecular_weight"], "LogP": l["crippen_logp"], "TPSA": p["tpsa"], "ESOL LogS": s["predicted_log_s"], "HBD": p["h_bond_donors"], "HBA": p["h_bond_acceptors"], "Rotatable Bonds": p["rotatable_bonds"], "SA Score": m["synthetic_accessibility"]}
        for prop, value in vals.items(): rows.append({"Compound": name, "Property": prop, "Value": value})
    return pd.DataFrame(rows)


def property_bar(results: list[dict], property_name: str):
    df = comparison_long_table(results)
    return px.bar(df[df["Property"] == property_name], x="Compound", y="Value", title=property_name)


def similarity_matrix(results: list[dict]) -> pd.DataFrame:
    gen = rdFingerprintGenerator.GetMorganGenerator(radius=2, fpSize=2048)
    names, fps = [], []
    for r in results:
        mol = Chem.MolFromSmiles(r["identity"]["isomeric_smiles"])
        names.append(r["metadata"]["compound_name"]); fps.append(gen.GetFingerprint(mol))
    matrix = []
    for fp in fps:
        matrix.append([float(DataStructs.TanimotoSimilarity(fp, other)) for other in fps])
    return pd.DataFrame(matrix, index=names, columns=names)
