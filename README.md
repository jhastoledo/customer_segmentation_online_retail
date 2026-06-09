# 🛍️ Customer Segmentation — Online Retail II

[![Python](https://img.shields.io/badge/Python-3.11-3776ab?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Pipeline-f7931e?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-ff4b4b?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![App](https://img.shields.io/badge/Streamlit-App%20Online-success?style=for-the-badge&logo=streamlit&logoColor=white)](https://customersegmentationonlineretail-rshyqxudsscgzmsg82a2vi.streamlit.app/)
[![KMeans](https://img.shields.io/badge/KMeans-k%3D4-6c5ce7?style=for-the-badge)](https://scikit-learn.org/stable/modules/clustering.html)
[![RFM](https://img.shields.io/badge/RFM-Analysis-00b894?style=for-the-badge)](https://en.wikipedia.org/wiki/RFM_(market_research))
[![SciPy](https://img.shields.io/badge/SciPy-Kruskal--Wallis-189fdd?style=for-the-badge)](https://scipy.org)
[![License](https://img.shields.io/badge/License-MIT-8b949e?style=for-the-badge)](LICENSE)

> Pipeline completa de clustering não supervisionado para segmentação de
> clientes a partir de dados **transacionais** de e-commerce — com construção
> de features **RFM**, `Pipeline` sklearn (`log1p → StandardScaler → KMeans`)
> e comparação rigorosa **KMeans vs DBSCAN**.

🔗 **[Acessar App no Streamlit Cloud](https://customersegmentationonlineretail-rshyqxudsscgzmsg82a2vi.streamlit.app/)**

---

## 📋 Sumário

- [Contexto](#contexto)
- [Resultados](#resultados)
- [Visualizações](#visualizações)
- [Pipeline](#pipeline)
- [Estrutura do Repositório](#estrutura-do-repositório)
- [Como Executar](#como-executar)
- [Principais Insights](#principais-insights)
- [Tecnologias](#tecnologias)
- [Autor](#autor)

---

## Contexto

O dataset **Online Retail II** contém mais de **1 milhão de transações** de um
e-commerce britânico de presentes e artigos de decoração, entre dezembro de 2009
e dezembro de 2011. O objetivo é segmentar a base de clientes em personas
acionáveis — permitindo estratégias de marketing diferenciadas por grupo.

Diferente de datasets com perfil pronto por cliente, aqui cada linha é uma
**transação**. A inteligência do projeto está em transformar ~1M de transações
em uma tabela **RFM** (Recency, Frequency, Monetary) por cliente, e então
clusterizar esse comportamento de compra.

| Dado | Valor |
|---|---|
| Fonte | Online Retail II (UCI Machine Learning Repository) |
| Transações brutas | 1.067.371 (2 abas: 2009-2010 + 2010-2011) |
| Transações após limpeza | 805.620 (75.5%) |
| Clientes segmentados | 5.878 |
| Período | Dez/2009 — Dez/2011 |
| Features de clustering | 3 (Recency, Frequency, Monetary) |
| Algoritmo final | KMeans (k=4) |

---

## Resultados

### Seleção do Modelo — KMeans vs DBSCAN

| Critério | KMeans (k=4) | Melhor DBSCAN |
|---|---|---|
| **Nº de clusters** | **4** | 2 |
| **Silhouette** ↑ | **0.365** | 0.279 |
| **Cobertura** | **100%** | 98% |
| **Maior cluster** | 1.974 (34%) | 4.160 (70%) |
| **Balanceamento** | bom | ruim (mega-cluster) |

> **Por que KMeans venceu?** O RFM tem densidade muito variável (nuvem densa de
> clientes pequenos + Campeões esparsos). O DBSCAN, com um `eps` global único, ou
> colapsa em mega-cluster (eps alto) ou descarta os Campeões como ruído (eps baixo).
> O particionamento do KMeans lida melhor com essa estrutura.

### Modelo Final — KMeans k=4

| Métrica | Valor |
|---|---|
| Silhouette | 0.365 |
| Davies-Bouldin | 0.930 |
| Calinski-Harabasz | 5.062 |
| Inércia | 4.918.64 |
| Fidelidade do surrogate | 90.6% |

### As 4 Personas RFM

| Persona | Clientes | Recency | Frequency | Monetary | % Receita | Ação |
|---|---|---|---|---|---|---|
| **Campeões** | 1.188 (20%) | 16 dias | 13 | £5.127 | **73.7%** | Fidelizar (VIP) |
| **Em Risco** | 1.465 (25%) | 185 dias | 5 | £1.509 | 16.5% | Retenção urgente |
| **Recentes/Promissores** | 1.251 (21%) | 24 dias | 3 | £743 | 6.1% | Nutrir 2ª/3ª compra |
| **Perdidos** | 1.974 (34%) | 404 dias | 1 | £284 | 3.6% | Reativação de baixo custo |

### Diferenciais da Refatoração

| Componente | Antes | Depois |
|---|---|---|
| Feature engineering | RFM manual em células soltas | Função reproduzível (limpeza + agregação) |
| Transformação | log/scaling fora do modelo | `log1p → StandardScaler` no `ColumnTransformer` |
| Modelo | KMeans isolado | `Pipeline` ponta a ponta + comparação DBSCAN |
| Artefatos | múltiplos pkl | **1 `pipeline_final.joblib`** |
| Inferência | manual a cada etapa | `pipeline.predict(RFM_cru)` |

---

## Visualizações

### EDA — Sazonalidade do Varejo
> Volume de transações por mês — picos claros no fim de ano (Natal)

![Série Temporal](reports/figures/nb01_serie_temporal.png)

---

### Seleção de k
> Métricas apontaram k=2 (divisão trivial bom/ruim); k=4 escolhido por
> alinhamento às personas RFM clássicas e acionabilidade de negócio

![Seleção de k](reports/figures/nb03_selecao_k.png)

---

### KMeans vs DBSCAN
> Comparação visual no espaço PCA 2D — o DBSCAN colapsa em mega-cluster
> e descarta os Campeões (canto superior direito) como ruído

![KMeans vs DBSCAN](reports/figures/nb04_comparacao_kmeans_dbscan.png)

---

### As 4 Personas RFM
> Recency × Monetary e Frequency × Monetary (escala log) — estratificação
> clara por comportamento de compra

![Scatter Personas](reports/figures/nb05_scatter_personas.png)

---

### Surrogate DecisionTree — Regras de Negócio
> Fidelidade 90.6% · regra-raiz `recency <= 64.5` separa ativos de inativos

![Árvore Surrogate](reports/figures/nb05_arvore_surrogate.png)

---

## Pipeline

```
NB01 → NB02 → NB03 → NB04 → NB05 → NB06
 EDA   Feat.  Base   Tuning  Inter  Rel.
       (RFM)  line  (DBSCAN) pret.
```

| Notebook | Descrição | Entregável |
|---|---|---|
| `01_eda.ipynb` | EDA transacional · mapeamento de anomalias (nulos, devoluções, cancelamentos) | 6 figuras |
| `02_feature_engineering.ipynb` | Construção do **RFM** · testes estatísticos (log-normalidade) · preprocessor | `rfm.parquet` + preprocessor |
| `03_modelagem_baseline.ipynb` | Avaliação PCA · seleção de k · **KMeans baseline (k=4)** | Baseline + métricas |
| `04_tuning.ipynb` | **DBSCAN desafiante** · k-distance · varredura eps · comparação | `pipeline_final.joblib` |
| `05_interpretabilidade.ipynb` | Personas RFM · Kruskal-Wallis · surrogate · devoluções | `personas.json` + 3 figuras |
| `06_relatorio_final.ipynb` | Consolidação · teste de integridade · relatório HTML | HTML GitHub Dark |

---

## Estrutura do Repositório

```
customer_segmentation_online_retail/
├── app/
│   ├── main.py                     # st.navigation() — 4 páginas
│   ├── utils.py                    # carregar_pipeline() + calcular_rfm()
│   ├── style.py                    # tema GitHub Dark
│   └── pages/
│       ├── 1_visao_geral.py        # funil, sazonalidade, Pareto
│       ├── 2_personas.py           # 4 personas + ações de negócio
│       ├── 3_explorar.py           # filtro interativo de clientes
│       └── 4_classificar.py        # upload → RFM → persona
├── configs/
│   └── config.yaml
├── data/
│   ├── raw/                        # online_retail_II.xlsx
│   └── processed/                  # parquets (rfm, features, clusterizados)
├── models/
│   ├── pipeline_final.joblib       # KMeans k=4 (log1p→scaler→KMeans)
│   ├── personas.json               # cluster → {nome, descrição, ação}
│   └── preprocessor.pkl            # referência
├── notebooks/                      # 6 notebooks
├── reports/
│   ├── figures/                    # figuras dos notebooks
│   └── relatorio_final.html        # GitHub Dark, figuras embutidas
├── src/
│   ├── config.py                   # CONFIG / CAMINHOS dinâmicos
│   ├── viz_config.py               # GitHub Dark Theme
│   ├── report.py                   # RelatorioHTML (reutilizável)
│   └── __init__.py
├── requirements.txt
└── README.md
```

---

## Como Executar

### 1. Clonar o repositório

```bash
git clone https://github.com/jhastoledo/customer_segmentation_online_retail.git
cd customer_segmentation_online_retail
```

### 2. Criar o ambiente

```bash
conda create -n singularity python=3.11
conda activate singularity
pip install -r requirements.txt
pip install -e .
```

### 3. Obter o dataset

Baixar `online_retail_II.xlsx` do
[UCI — Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii)
e colocar em `data/raw/`.

### 4. Rodar os notebooks

```bash
jupyter lab
```

### 5. Rodar o app

```bash
streamlit run app/main.py
```

---

## Principais Insights

### O Pareto da base — 20% dos clientes, 74% da receita
Os **Campeões** são apenas ~20% dos clientes, mas concentram ~74% da receita
total. Perder um único cliente desse grupo dói mais que perder dezenas de
Perdidos. A segmentação revela exatamente onde proteger margem.

### Em Risco é o segmento de maior ROI de retenção
Os clientes **Em Risco** já foram bons (frequência e valor acima da média),
mas estão esfriando (recency de 185 dias). Recuperá-los antes que virem
Perdidos tem retorno muito maior que reativar quem já saiu.

### Devolução é correlato de engajamento, não de churn
**82.5% dos Campeões** já fizeram devoluções — mas isso é subproduto do alto
volume de compra, não insatisfação. Sugere uma política de devolução
**flexível** para os clientes mais valiosos, não restritiva.

### DBSCAN testado e descartado com fundamento
Em vez de assumir o KMeans, o DBSCAN foi avaliado rigorosamente. O k-distance
plot revelou densidade altamente variável no RFM, e a varredura de `eps`
confirmou que nenhuma configuração superou o KMeans — um resultado documentado,
não uma escolha por conveniência.

### Clusters explicáveis por regras simples (surrogate 90.6%)
Uma árvore de decisão rasa reproduz 90.6% das fronteiras do KMeans usando
regras legíveis em R/F/M. A regra-raiz `recency <= 64.5` separa clientes
ativos de inativos — uma lógica que um time de marketing aplica sem o modelo.

### Importância equilibrada das dimensões RFM

| # | Feature | Importância | Papel |
|---|---|---|---|
| 1 | Monetary | 37.1% | Define o valor do cliente |
| 2 | Recency | 32.8% | Separa ativos de inativos |
| 3 | Frequency | 30.1% | Refina o engajamento |

---

## Tecnologias

**Linguagem**

![Python](https://img.shields.io/badge/Python-3.11-3776ab?style=for-the-badge&logo=python&logoColor=white)

**Dados e Análise**

![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?style=for-the-badge&logo=scipy&logoColor=white)

**Machine Learning**

![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![KMeans](https://img.shields.io/badge/KMeans-Clustering-6c5ce7?style=for-the-badge)
![DBSCAN](https://img.shields.io/badge/DBSCAN-Density-00b894?style=for-the-badge)

**Visualização e App**

![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logo=python&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

**Ambiente**

![Conda](https://img.shields.io/badge/Conda-44A833?style=for-the-badge&logo=anaconda&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)

---

## Autor

<div align="center">

### Jhonnes Toledo

**Físico (BSc & MSc — UFJF) | Pós-graduando em Data Science (UNINASSAU)**

Data Science practitioner com background em física, estatística e
machine learning. Experiência em Python, análise exploratória,
modelagem preditiva e deploy de aplicações.

<br>

[![LinkedIn](https://img.shields.io/badge/-LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/jhonnestoledo/)
[![GitHub](https://img.shields.io/badge/-GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/jhastoledo)
[![Outlook](https://img.shields.io/badge/-Outlook-0078D4?style=for-the-badge&logo=microsoft-outlook&logoColor=white)](mailto:jas_toledo@hotmail.com)

</div>

---

<div align="center">
  <i>5.878 clientes · 4 personas RFM · KMeans k=4 > DBSCAN ·
  Campeões = 20% dos clientes, 74% da receita · Surrogate 90.6%</i>
</div>
