"""Tema visual do app (GitHub Dark) — espelha o viz_config dos notebooks."""
import streamlit as st

CORES = {
    "fundo":    "#0d1117",
    "surf":     "#161b22",
    "borda":    "#30363d",
    "texto":    "#e6edf3",
    "texto2":   "#8b949e",
    "azul":     "#58a6ff",
    "verde":    "#3fb950",
    "roxo":     "#d2a8ff",
    "laranja":  "#ffa657",
    "vermelho": "#ff7b72",
    "amarelo":  "#e3b341",
}

# Paleta por cluster (mesma ordem dos notebooks)
PALETTE = ["#58a6ff", "#ff7b72", "#3fb950", "#d2a8ff", "#ffa657", "#79c0ff"]

def aplicar_estilo():
    """Injeta CSS global com o tema dark."""
    c = CORES
    st.markdown(f"""
    <style>
      .stApp {{ background: {c['fundo']}; color: {c['texto']}; }}
      h1, h2, h3 {{ color: {c['azul']}; }}
      [data-testid="stSidebar"] {{ background: {c['surf']};
        border-right: 1px solid {c['borda']}; }}
      [data-testid="stMetricValue"] {{ color: {c['verde']}; }}
      .stDataFrame {{ border: 1px solid {c['borda']}; border-radius: 8px; }}
      div[data-testid="stMetric"] {{ background: {c['surf']};
        border: 1px solid {c['borda']}; border-radius: 8px; padding: 12px 16px; }}
      .persona-card {{ background: {c['surf']}; border: 1px solid {c['borda']};
        border-left: 4px solid {c['azul']}; border-radius: 8px;
        padding: 16px 20px; margin: 10px 0; }}
      .persona-card h3 {{ margin-top: 0; }}
      .acao-box {{ background: {c['fundo']}; border: 1px dashed {c['borda']};
        border-radius: 6px; padding: 10px 14px; margin-top: 10px;
        color: {c['laranja']}; font-size: 0.95em; }}
    </style>
    """, unsafe_allow_html=True)