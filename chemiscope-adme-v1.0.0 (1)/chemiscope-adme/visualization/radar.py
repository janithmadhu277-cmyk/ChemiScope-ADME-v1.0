from __future__ import annotations

import math
from io import BytesIO

import matplotlib.pyplot as plt
import numpy as np
import plotly.graph_objects as go


def _profile_values(result: dict) -> tuple[list[str], list[float], dict]:
    p = result["physicochemical"]
    logp = result["lipophilicity"]["crippen_logp"]
    logs = result["solubility"]["predicted_log_s"]
    raw = {
        "LIPO (LogP)": logp,
        "SIZE (MW)": p["molecular_weight"],
        "POLAR (TPSA)": p["tpsa"],
        "INSOLU (-LogS)": -logs,
        "INSATU (1-FCsp3)": 1 - p["fraction_csp3"],
        "FLEX (RB)": p["rotatable_bonds"],
    }
    # 0–1 desirability transforms centered on broadly used medicinal-chemistry zones.
    scores = [
        max(0, 1 - abs(logp - 2.5) / 4.5),
        max(0, 1 - abs(p["molecular_weight"] - 350) / 350),
        max(0, 1 - abs(p["tpsa"] - 75) / 100),
        max(0, 1 - max(0, -logs - 2) / 5),
        max(0, min(1, p["fraction_csp3"] / 0.6)),
        max(0, 1 - p["rotatable_bonds"] / 15),
    ]
    return ["LIPO", "SIZE", "POLAR", "INSOLU", "INSATU", "FLEX"], scores, raw


def bioavailability_radar(result: dict) -> tuple[go.Figure, dict]:
    labels, scores, raw = _profile_values(result)
    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(r=scores + [scores[0]], theta=labels + [labels[0]], fill="toself", name="Molecule profile"))
    fig.add_trace(go.Scatterpolar(r=[0.65] * 7, theta=labels + [labels[0]], mode="lines", name="Reference desirability contour"))
    fig.update_layout(polar=dict(radialaxis=dict(visible=True, range=[0, 1])), showlegend=True, margin=dict(l=40, r=40, t=45, b=35), title="ChemiScope Bioavailability Radar")
    return fig, raw


def radar_png(result: dict) -> bytes:
    labels, scores, _ = _profile_values(result)
    angles = np.linspace(0, 2 * np.pi, len(labels), endpoint=False).tolist()
    values = scores + [scores[0]]
    angles += angles[:1]
    fig = plt.figure(figsize=(6, 6))
    ax = fig.add_subplot(111, polar=True)
    ax.plot(angles, values, linewidth=2)
    ax.fill(angles, values, alpha=0.18)
    ax.plot(angles, [0.65] * len(angles), linestyle="--")
    ax.set_thetagrids(np.degrees(angles[:-1]), labels)
    ax.set_ylim(0, 1)
    ax.set_title("ChemiScope Bioavailability Radar")
    buf = BytesIO(); fig.savefig(buf, format="png", dpi=160, bbox_inches="tight"); plt.close(fig)
    return buf.getvalue()
