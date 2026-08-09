from __future__ import annotations

from io import BytesIO
import matplotlib.pyplot as plt
import numpy as np
import plotly.graph_objects as go


def _ellipse(cx: float, cy: float, rx: float, ry: float, n: int = 180):
    t = np.linspace(0, 2 * np.pi, n)
    return cx + rx * np.cos(t), cy + ry * np.sin(t)


def boiled_egg_figure(result: dict, name: str = "Molecule") -> go.Figure:
    # Regions are ChemiScope visualization guides, not exact SwissADME/WLOGP contours.
    wx, wy = _ellipse(2.0, 70, 4.3, 68)
    yx, yy = _ellipse(2.0, 45, 2.2, 43)
    logp = result["lipophilicity"]["crippen_logp"]
    tpsa = result["physicochemical"]["tpsa"]
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=wx, y=wy, fill="toself", mode="lines", name="Approx. GI-friendly region", opacity=0.25))
    fig.add_trace(go.Scatter(x=yx, y=yy, fill="toself", mode="lines", name="Approx. BBB-friendly region", opacity=0.35))
    fig.add_trace(go.Scatter(x=[logp], y=[tpsa], mode="markers+text", text=[name], textposition="top center", marker=dict(size=13), name=name))
    fig.update_layout(title="BOILED-Egg-inspired physicochemical map", xaxis_title="Crippen LogP", yaxis_title="TPSA (Å²)", xaxis=dict(range=[-4, 8]), yaxis=dict(range=[0, 180]), margin=dict(l=50, r=30, t=55, b=45))
    return fig


def boiled_egg_multi(points: list[dict]) -> go.Figure:
    wx, wy = _ellipse(2.0, 70, 4.3, 68); yx, yy = _ellipse(2.0, 45, 2.2, 43)
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=wx, y=wy, fill="toself", mode="lines", name="Approx. GI-friendly region", opacity=0.20))
    fig.add_trace(go.Scatter(x=yx, y=yy, fill="toself", mode="lines", name="Approx. BBB-friendly region", opacity=0.30))
    for p in points:
        fig.add_trace(go.Scatter(x=[p["logp"]], y=[p["tpsa"]], mode="markers+text", text=[p["name"]], textposition="top center", name=p["name"]))
    fig.update_layout(title="BOILED-Egg-inspired comparison", xaxis_title="Crippen LogP", yaxis_title="TPSA (Å²)", xaxis=dict(range=[-4, 8]), yaxis=dict(range=[0, 180]))
    return fig


def boiled_egg_png(result: dict, name: str = "Molecule") -> bytes:
    wx, wy = _ellipse(2.0, 70, 4.3, 68); yx, yy = _ellipse(2.0, 45, 2.2, 43)
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.fill(wx, wy, alpha=0.18, label="Approx. GI-friendly region")
    ax.fill(yx, yy, alpha=0.25, label="Approx. BBB-friendly region")
    ax.scatter([result["lipophilicity"]["crippen_logp"]], [result["physicochemical"]["tpsa"]], s=70)
    ax.annotate(name, (result["lipophilicity"]["crippen_logp"], result["physicochemical"]["tpsa"]))
    ax.set_xlim(-4, 8); ax.set_ylim(0, 180); ax.set_xlabel("Crippen LogP"); ax.set_ylabel("TPSA (Å²)"); ax.set_title("BOILED-Egg-inspired physicochemical map"); ax.legend()
    buf = BytesIO(); fig.savefig(buf, format="png", dpi=160, bbox_inches="tight"); plt.close(fig)
    return buf.getvalue()
