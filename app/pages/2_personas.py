"""Página 2 — As 4 personas RFM com perfil e ação de negócio."""
import streamlit as st
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))
from utils import carregar_features, carregar_personas
from style import CORES, PALETTE

st.title("👥 Personas RFM")
st.caption("Perfil e ação recomendada para cada segmento")

features = carregar_features()
personas = carregar_personas()

# ── Perfil mediano por persona ───────────────────────────────────
perfil = features.groupby("persona").agg(
    clientes=("cluster", "size"),
    recency=("recency", "median"),
    frequency=("frequency", "median"),
    monetary=("monetary", "median"),
).round(1)

# ── Card por persona (ordem por cluster) ─────────────────────────
ordem = sorted(personas.keys(), key=lambda k: int(k))
for k in ordem:
    p = personas[k]
    nome = p["nome"]
    if nome not in perfil.index:
        continue
    linha = perfil.loc[nome]
    cor = PALETTE[int(k)]
    st.markdown(f"""
    <div style="background:{CORES['surf']}; border:1px solid {CORES['borda']};
    border-left:5px solid {cor}; border-radius:8px; padding:16px 20px; margin:10px 0;">
      <h3 style="margin:0; color:{cor};">{nome}
        <span style="color:{CORES['texto2']}; font-size:0.7em;">
        · {int(linha['clientes'])} clientes</span></h3>
      <p style="color:{CORES['texto']}; margin:8px 0;">{p['descricao']}</p>
      <div style="display:flex; gap:24px; margin:10px 0; color:{CORES['texto2']};">
        <span>Recency: <b style="color:{CORES['texto']}">{linha['recency']:.0f} dias</b></span>
        <span>Frequency: <b style="color:{CORES['texto']}">{linha['frequency']:.0f}</b></span>
        <span>Monetary: <b style="color:{CORES['texto']}">£{linha['monetary']:.0f}</b></span>
      </div>
      <div style="background:{CORES['fundo']}; border:1px dashed {CORES['borda']};
      border-radius:6px; padding:10px 14px; color:{CORES['laranja']};">
        🎯 {p['acao']}
      </div>
    </div>
    """, unsafe_allow_html=True)