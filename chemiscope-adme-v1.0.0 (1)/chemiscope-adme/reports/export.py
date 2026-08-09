from __future__ import annotations

import json
from io import BytesIO
import pandas as pd


def result_to_json_bytes(result: dict) -> bytes:
    return json.dumps(result, indent=2, default=str).encode("utf-8")


def result_to_flat_dataframe(result: dict) -> pd.DataFrame:
    rows = []
    sections = ["identity", "physicochemical", "lipophilicity", "solubility"]
    for section in sections:
        for key, value in result.get(section, {}).items():
            if isinstance(value, (dict, list)):
                continue
            rows.append({"Section": section, "Property": key, "Value": value})
    for rule, info in result.get("druglikeness", {}).items():
        rows.append({"Section": "druglikeness", "Property": rule, "Value": info.get("status")})
    return pd.DataFrame(rows)


def result_to_csv_bytes(result: dict) -> bytes:
    return result_to_flat_dataframe(result).to_csv(index=False).encode("utf-8")


def result_to_excel_bytes(result: dict) -> bytes:
    buf = BytesIO()
    with pd.ExcelWriter(buf, engine="openpyxl") as writer:
        result_to_flat_dataframe(result).to_excel(writer, sheet_name="Summary", index=False)
        pd.DataFrame([result.get("identity", {})]).to_excel(writer, sheet_name="Identity", index=False)
        pd.DataFrame([result.get("physicochemical", {})]).to_excel(writer, sheet_name="Physicochemical", index=False)
        pd.DataFrame(result.get("interpretation", [])).to_excel(writer, sheet_name="Interpretation", index=False)
        pd.DataFrame([result.get("advanced_descriptors", {})]).T.reset_index().rename(columns={"index": "Descriptor", 0: "Value"}).to_excel(writer, sheet_name="RDKit Descriptors", index=False)
    return buf.getvalue()
