import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(
    page_title="Marriage Nepal",
    page_icon="♠️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
    header, footer, #MainMenu {
        display: none !important;
    }

    .block-container {
        padding: 0 !important;
        max-width: 100% !important;
    }

    iframe {
        width: 100% !important;
        height: 100dvh !important;
        border: none !important;
    }
</style>
""", unsafe_allow_html=True)

html_file = Path(__file__).parent / "index.html"
html_code = html_file.read_text(encoding="utf-8")

components.html(html_code, height=850, scrolling=True)
