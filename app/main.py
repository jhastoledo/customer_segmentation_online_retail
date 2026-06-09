"""Customer Segmentation — Online Retail II | App Streamlit (entry point)."""
import streamlit as st
from style import aplicar_estilo

st.set_page_config(
    page_title="Segmentação RFM — Online Retail II",
    page_icon="🛍️",
    layout="wide",
)
aplicar_estilo()

# ── Navegação entre as 4 páginas ─────────────────────────────────
paginas = [
    st.Page("pages/1_visao_geral.py", title="Visão Geral",   icon="📊"),
    st.Page("pages/2_personas.py",    title="Personas RFM",  icon="👥"),
    st.Page("pages/3_explorar.py",    title="Explorar",      icon="🔍"),
    st.Page("pages/4_classificar.py", title="Classificar",   icon="🎯"),
]
nav = st.navigation(paginas)
nav.run()