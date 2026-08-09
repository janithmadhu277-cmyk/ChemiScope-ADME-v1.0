from __future__ import annotations


def property_interpretations(result: dict) -> list[dict]:
    p = result["physicochemical"]
    l = result["lipophilicity"]
    s = result["solubility"]
    rows = []

    mw = p["molecular_weight"]
    rows.append({"property": "Molecular Weight", "value": mw, "unit": "g/mol", "reference_range": "Common oral drug-like screen: ≤500", "status": "PASS" if mw <= 500 else "WARNING", "interpretation": "Within a commonly used small-molecule oral drug-likeness threshold." if mw <= 500 else "Above a common Rule-of-Five molecular-weight threshold; this does not by itself establish poor developability.", "method": "RDKit molecular weight"})

    logp = l["crippen_logp"]
    rows.append({"property": "Crippen LogP", "value": logp, "unit": "", "reference_range": "Rule-of-Five screen: ≤5", "status": "PASS" if logp <= 5 else "WARNING", "interpretation": "Lipophilicity is within the conventional Rule-of-Five threshold." if logp <= 5 else "High calculated lipophilicity may be associated with solubility or disposition limitations.", "method": l["method"]})

    tpsa = p["tpsa"]
    rows.append({"property": "TPSA", "value": tpsa, "unit": "Å²", "reference_range": "Veber screen: ≤140 Å²", "status": "PASS" if tpsa <= 140 else "WARNING", "interpretation": "Polarity is within the Veber oral-bioavailability screening threshold." if tpsa <= 140 else "High polar surface area can limit passive membrane permeation.", "method": "RDKit fragment-based TPSA"})

    rows.append({"property": "ESOL LogS", "value": s["predicted_log_s"], "unit": "log10(mol/L)", "reference_range": "Descriptive application category: " + s["qualitative_class"], "status": "INFO", "interpretation": f"ESOL estimates {s['qualitative_class'].lower()} aqueous solubility in this application classification.", "method": s["model"]})
    return rows


def overall_summary(result: dict) -> str:
    p = result["physicochemical"]
    l = result["lipophilicity"]
    s = result["solubility"]
    d = result["druglikeness"]
    m = result["medicinal_chemistry"]
    passes = sum(1 for x in d.values() if x["status"] == "PASS")
    sa_text = "unavailable" if m["synthetic_accessibility"] is None else f"{m['synthetic_accessibility']:.2f}/10"
    return (
        f"The analyzed molecule has a molecular weight of {p['molecular_weight']:.2f} g/mol, a calculated Crippen LogP of {l['crippen_logp']:.2f}, "
        f"and a TPSA of {p['tpsa']:.2f} Å². It passes {passes} of the five implemented drug-likeness filters. "
        f"The ESOL model estimates LogS {s['predicted_log_s']:.2f} ({s['qualitative_class'].lower()} by the application's descriptive bins). "
        f"PAINS alerts: {m['pains_count']}; Brenk alerts: {m['brenk_count']}; synthetic accessibility score: {sa_text}. "
        "These computational results support preliminary prioritization and education but do not replace experimental pharmacokinetic, toxicological, efficacy, or synthetic validation."
    )
