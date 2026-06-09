"""Página 3 — Exploração e filtro interativo de clientes."""
import streamlit as st
import plotly.express as px
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))
from utils import carregar_features
from style import CORES, PALETTE

st.title("🔍 Explorar Clientes")
st.caption("Filtre a base e inspecione os segmentos")

features = carregar_features().reset_index()

# ── Filtros na sidebar ───────────────────────────────────────────
st.sidebar.header("Filtros")
personas_sel = st.sidebar.multiselect(
    "Personas", options=sorted(features["persona"].unique()),
    default=sorted(features["persona"].unique()))

r_max = int(features["recency"].max())
recency_sel = st.sidebar.slider("Recency máxima (dias)", 0, r_max, r_max)

filtrado = features[
    (features["persona"].isin(personas_sel)) &
    (features["recency"] <= recency_sel)
]

st.metric("Clientes filtrados", f"{len(filtrado):,}")

# ── Scatter R×M interativo ───────────────────────────────────────
fig = px.scatter(
    filtrado, x="recency", y="monetary", color="persona",
    color_discrete_sequence=PALETTE, log_y=True,
    hover_data=["frequency", "n_devolucoes"],
    labels={"recency": "Recency (dias)", "monetary": "Monetary (£, log)"},
)
fig.update_layout(plot_bgcolor=CORES["surf"], paper_bgcolor=CORES["fundo"],
                  font_color=CORES["texto"], height=460)
st.plotly_chart(fig, use_container_width=True)

# ── Tabela dos clientes filtrados ────────────────────────────────
st.dataframe(
    filtrado[["id_cliente", "recency", "frequency", "monetary",
              "n_devolucoes", "persona"]].sort_values("monetary", ascending=False),
    use_container_width=True, height=320,
)