from __future__ import annotations

import html


def generate_html_report(result: dict) -> bytes:
    name = html.escape(result["metadata"]["compound_name"])
    identity = result["identity"]
    p = result["physicochemical"]
    d = result["druglikeness"]
    rules = "".join(f"<li><b>{html.escape(k)}</b>: {html.escape(v['status'])} — {html.escape('; '.join(v['violations']) or 'No violations')}</li>" for k, v in d.items())
    body = f"""<!doctype html><html><head><meta charset='utf-8'><title>ChemiScope ADME report - {name}</title>
    <style>body{{font-family:Arial,sans-serif;max-width:960px;margin:40px auto;line-height:1.55;color:#172033}}table{{border-collapse:collapse;width:100%}}td,th{{border:1px solid #ddd;padding:8px}}.note{{background:#f1f5f9;padding:14px;border-radius:8px}}</style></head><body>
    <h1>ChemiScope ADME Report</h1><h2>{name}</h2>
    <p><b>SMILES:</b> {html.escape(identity['isomeric_smiles'])}</p>
    <h3>Molecular profile</h3><table><tr><th>Property</th><th>Value</th></tr>
    <tr><td>Formula</td><td>{identity['formula']}</td></tr><tr><td>MW</td><td>{p['molecular_weight']:.3f} g/mol</td></tr><tr><td>TPSA</td><td>{p['tpsa']:.3f} Å²</td></tr><tr><td>Crippen LogP</td><td>{result['lipophilicity']['crippen_logp']:.3f}</td></tr><tr><td>ESOL LogS</td><td>{result['solubility']['predicted_log_s']:.3f}</td></tr></table>
    <h3>Drug-likeness</h3><ul>{rules}</ul>
    <h3>Medicinal chemistry</h3><p>PAINS alerts: {result['medicinal_chemistry']['pains_count']} · Brenk alerts: {result['medicinal_chemistry']['brenk_count']} · SA score: {result['medicinal_chemistry']['synthetic_accessibility']}</p>
    <h3>Scientific interpretation</h3><p>{html.escape(result['summary'])}</p>
    <div class='note'>Research and educational use only. Computational estimates are not experimentally confirmed pharmacokinetic, toxicological, therapeutic or clinical results.</div>
    <p><small>ChemiScope ADME v{result['metadata']['application_version']} · RDKit {result['metadata']['rdkit_version']} · Python {result['metadata']['python_version']} · {result['metadata']['analysis_utc']}</small></p>
    </body></html>"""
    return body.encode("utf-8")
