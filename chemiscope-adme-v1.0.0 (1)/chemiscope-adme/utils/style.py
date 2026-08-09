from __future__ import annotations

from pathlib import Path
import streamlit as st


def apply_css() -> None:
    css_path = Path(__file__).resolve().parents[1] / "assets" / "styles.css"
    if css_path.exists():
        st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)


def footer(app_name: str, version: str) -> None:
    st.markdown("---")
    st.caption(f"{app_name} v{version} · Computational research/education software · Validate predictions experimentally.")
