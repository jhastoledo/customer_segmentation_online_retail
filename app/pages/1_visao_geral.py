"""Página 1 — Visão geral: funil, sazonalidade, Pareto, distribuição."""
import streamlit as st
import plotly.express as px
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))
from utils import carregar_features, carregar_personas
from style import CORES, PALETTE

st.title("📊 Visão Geral")
st.caption("Segmentação RFM de 5.878 clientes · e-commerce britânico (2009–2011)")

features = carregar_features()
personas = carregar_personas()

# ── Métricas-chave (o funil) ─────────────────────────────────────
c1, c2, c3, c4 = st.columns(4)
c1.metric("Clientes segmentados", f"{len(features):,}")
c2.metric("Personas", features["persona"].nunique())
c3.metric("Receita total", f"£{features['monetary'].sum()/1e6:.1f}M")
camp = features[features["persona"] == "Campeões"]
c4.metric("Receita dos Campeões", f"{camp['monetary'].sum()/features['monetary'].sum()*100:.0f}%")

st.divider()

# ── Distribuição de clientes e receita por persona ───────────────
col_esq, col_dir = st.columns(2)

with col_esq:
    st.subheader("Clientes por persona")
    dist = features["persona"].value_counts()
    fig = px.bar(x=dist.values, y=dist.index, orientation="h",
                 color=dist.index, color_discrete_sequence=PALETTE)
    fig.update_layout(showlegend=False, plot_bgcolor=CORES["surf"],
                      paper_bgcolor=CORES["fundo"], font_color=CORES["texto"],
                      xaxis_title="clientes", yaxis_title="", height=320)
    st.plotly_chart(fig, use_container_width=True)

with col_dir:
    st.subheader("Receita por persona")
    rec = features.groupby("persona")["monetary"].sum().sort_values()
    fig = px.bar(x=rec.values, y=rec.index, orientation="h",
                 color=rec.index, color_discrete_sequence=PALETTE)
    fig.update_layout(showlegend=False, plot_bgcolor=CORES["surf"],
                      paper_bgcolor=CORES["fundo"], font_color=CORES["texto"],
                      xaxis_title="receita (£)", yaxis_title="", height=320)
    st.plotly_chart(fig, use_container_width=True)

# ── O insight do Pareto ──────────────────────────────────────────
st.divider()
st.subheader("💡 O Pareto da base")
st.markdown(f"""
<div style="background:{CORES['surf']}; border:1px solid {CORES['borda']};
border-left:4px solid {CORES['verde']}; border-radius:8px; padding:16px 20px;">
Os <b>Campeões</b> são ~20% dos clientes mas concentram <b>~74% da receita</b>.
No extremo oposto, os <b>Perdidos</b> são ~34% dos clientes e apenas ~3.6% da receita.
A segmentação revela onde proteger margem (reter Campeões e Em Risco) e onde
gastar pouco (Perdidos).
</div>
""", unsafe_allow_html=True)