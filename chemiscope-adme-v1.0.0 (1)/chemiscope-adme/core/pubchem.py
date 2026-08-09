from __future__ import annotations

import requests

BASE = "https://pubchem.ncbi.nlm.nih.gov/rest/pug"


def lookup_pubchem(identifier: str, namespace: str = "inchikey", timeout: int = 8) -> dict | None:
    if not identifier:
        return None
    encoded = requests.utils.quote(identifier, safe="")
    props = "IUPACName,CanonicalSMILES,IsomericSMILES,InChIKey"
    url = f"{BASE}/compound/{namespace}/{encoded}/property/{props}/JSON"
    r = requests.get(url, timeout=timeout)
    if r.status_code != 200:
        return None
    data = r.json()
    rows = data.get("PropertyTable", {}).get("Properties", [])
    return rows[0] if rows else None
