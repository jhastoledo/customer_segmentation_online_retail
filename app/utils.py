"""Carregamento de artefatos (com cache) e lógica RFM para o modo upload."""
from pathlib import Path
import json
import joblib
import numpy as np
import pandas as pd
import streamlit as st

# Raiz do projeto: app/utils.py → sobe 2 níveis (deploy-safe)
ROOT        = Path(__file__).resolve().parent.parent
MODELS_DIR  = ROOT / "models"
DADOS_PRO   = ROOT / "data" / "processed"

RFM_COLS = ["recency", "frequency", "monetary"]

# ── Carregamento com cache ───────────────────────────────────────
@st.cache_resource
def carregar_pipeline():
    """Pipeline final (log1p→scaler→KMeans). Cache de recurso (objeto pesado)."""
    return joblib.load(MODELS_DIR / "pipeline_final.joblib")

@st.cache_data
def carregar_personas():
    """Dicionário cluster → {nome, descrição, ação}."""
    with open(MODELS_DIR / "personas.json", encoding="utf-8") as f:
        return json.load(f)

@st.cache_data
def carregar_features():
    """Base de clientes clusterizados (RFM + cluster + persona)."""
    return pd.read_parquet(DADOS_PRO / "features.parquet")

# ── Lógica RFM para o modo upload (replica o NB02) ───────────────
COLS_DATASET = {"Invoice", "Quantity", "InvoiceDate", "Price", "Customer ID"}

def detectar_formato(df: pd.DataFrame) -> str:
    """Detecta se o upload é 'transacional' (dataset) ou 'rfm' (pronto)."""
    cols = set(df.columns)
    if {"recency", "frequency", "monetary"}.issubset({c.lower() for c in cols}):
        return "rfm"
    if COLS_DATASET.issubset(cols):
        return "transacional"
    return "desconhecido"

def calcular_rfm(df: pd.DataFrame) -> pd.DataFrame:
    """
    Constrói RFM a partir de transações (replica a limpeza+agregação do NB02).
    Espera colunas: Invoice, Quantity, InvoiceDate, Price, Customer ID.
    """
    df = df.copy()
    df["Invoice"]   = df["Invoice"].astype(str)
    df = df[df["Customer ID"].notna()].copy()
    df["Customer ID"] = df["Customer ID"].astype(int)

    # Remove devoluções/cancelamentos e preços inválidos (Opção B do NB02)
    eh_devolucao = (df["Quantity"] < 0) | (df["Invoice"].str.startswith("C"))
    df = df[~eh_devolucao]
    df = df[(df["Price"] > 0) & (df["Quantity"] > 0)].copy()
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
    df["valor_total"] = df["Quantity"] * df["Price"]

    data_ref = df["InvoiceDate"].max() + pd.Timedelta(days=1)
    rfm = df.groupby("Customer ID").agg(
        recency=("InvoiceDate", lambda x: (data_ref - x.max()).days),
        frequency=("Invoice", "nunique"),
        monetary=("valor_total", "sum"),
    )
    return rfm

def classificar(rfm: pd.DataFrame, pipeline, personas: dict) -> pd.DataFrame:
    """Aplica o pipeline e anexa cluster + nome da persona."""
    out = rfm.copy()
    out["cluster"] = pipeline.predict(rfm[RFM_COLS])
    out["persona"] = out["cluster"].map(lambda c: personas[str(c)]["nome"])
    return out

@st.cache_data
def gerar_csv_exemplo() -> bytes:
    """CSV de exemplo (formato dataset) para o usuário baixar e testar."""
    exemplo = pd.DataFrame([
        {"Invoice": "536365", "Quantity": 6,  "InvoiceDate": "2011-12-01 08:26", "Price": 2.55, "Customer ID": 17850},
        {"Invoice": "536365", "Quantity": 8,  "InvoiceDate": "2011-12-01 08:26", "Price": 3.39, "Customer ID": 17850},
        {"Invoice": "536800", "Quantity": 2,  "InvoiceDate": "2011-11-15 10:00", "Price": 5.95, "Customer ID": 17850},
        {"Invoice": "536500", "Quantity": 1,  "InvoiceDate": "2010-02-10 14:30", "Price": 12.0, "Customer ID": 12999},
    ])
    return exemplo.to_csv(index=False).encode("utf-8")