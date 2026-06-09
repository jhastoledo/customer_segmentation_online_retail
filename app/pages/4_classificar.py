"""Página 4 — Upload de transações → calcula RFM → classifica."""
import streamlit as st
import pandas as pd
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))
from utils import (carregar_pipeline, carregar_personas, detectar_formato,
                   calcular_rfm, classificar, gerar_csv_exemplo)
from style import CORES, PALETTE

st.title("🎯 Classificar Clientes")
st.caption("Envie transações — o app calcula o RFM e atribui a persona")

pipeline = carregar_pipeline()
personas = carregar_personas()

# ── Instruções + arquivo de exemplo ──────────────────────────────
with st.expander("ℹ️ Formato aceito"):
    st.markdown("""
    O app **detecta automaticamente** dois formatos:
    - **Transacional** (como o dataset): colunas `Invoice`, `Quantity`,
      `InvoiceDate`, `Price`, `Customer ID` — o RFM é calculado.
    - **RFM pronto**: colunas `recency`, `frequency`, `monetary` — classifica direto.
    """)
    st.download_button("📥 Baixar CSV de exemplo", gerar_csv_exemplo(),
                       "exemplo_transacoes.csv", "text/csv")

arquivo = st.file_uploader("Arquivo CSV ou Excel", type=["csv", "xlsx"])

if arquivo is not None:
    # ── Leitura ──────────────────────────────────────────────────
    if arquivo.name.endswith(".csv"):
        df = pd.read_csv(arquivo)
    else:
        df = pd.read_excel(arquivo)

    formato = detectar_formato(df)

    if formato == "desconhecido":
        st.error("Formato não reconhecido. Baixe o CSV de exemplo para ver as "
                 "colunas esperadas.")
    else:
        # ── Obter RFM ────────────────────────────────────────────
        if formato == "transacional":
            st.info(f"Formato transacional detectado · {len(df):,} linhas → calculando RFM…")
            rfm = calcular_rfm(df)
        else:
            st.info(f"Formato RFM detectado · {len(df):,} clientes")
            rfm = df.set_index(df.columns[0]) if df.index.name is None else df

        # ── Classificar ──────────────────────────────────────────
        resultado = classificar(rfm, pipeline, personas)

        st.success(f"✅ {len(resultado):,} clientes classificados")

        # Distribuição
        dist = resultado["persona"].value_counts()
        cols = st.columns(len(dist))
        for col, (nome, n) in zip(cols, dist.items()):
            col.metric(nome, n)

        # Tabela + ação por persona
        st.dataframe(resultado.reset_index(), use_container_width=True, height=360)

        # Download do resultado
        csv_out = resultado.reset_index().to_csv(index=False).encode("utf-8")
        st.download_button("📥 Baixar resultado", csv_out,
                           "clientes_classificados.csv", "text/csv")