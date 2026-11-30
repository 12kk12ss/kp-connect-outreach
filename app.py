"""K&P Connect Outreach Agent: serves the outreach drafting page through Streamlit."""
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="K&P Connect Outreach Agent", page_icon="✉️", layout="wide")

# Trim Streamlit's side padding so the page fills the window.
# Keep Streamlit's header visible: it holds the Share button.
st.markdown(
    "<style>.block-container{padding:2.5rem 0 0 !important;max-width:100% !important}</style>",
    unsafe_allow_html=True,
)

html = (Path(__file__).parent / "index.html").read_text(encoding="utf-8")
components.html("<!doctype html><meta charset='utf-8'>" + html, height=1800, scrolling=True)
