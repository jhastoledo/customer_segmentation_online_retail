# 📖 Dicionário de Dados — Online Retail II

Dataset transacional real de um e-commerce britânico de presentes e artigos de
decoração — amplamente usado como benchmark em projetos de segmentação de
clientes e análise RFM.

**Fonte:** [Online Retail II — UCI ML Repository](https://archive.ics.uci.edu/dataset/502/online+retail+ii)
**Arquivo:** `online_retail_II.xlsx`
**Transações:** 1.067.371 (2 abas: `Year 2009-2010` + `Year 2010-2011`)
**Colunas originais:** 8
**Período:** Dezembro/2009 — Dezembro/2011
**Nota:** Dados transacionais reais — cada linha é um item de uma fatura.

---

## Features Originais (nível transacional)

| Coluna | Tipo | Descrição | Observações |
|---|---|---|---|
| `Invoice` | str | Número da fatura | Prefixo **`C`** indica cancelamento/devolução |
| `StockCode` | str | Código do produto | Alfanumérico (ex.: `POST`, `BANK CHARGES`) |
| `Description` | str | Nome do produto | 0.41% nulos — irrelevante para o RFM |
| `Quantity` | int | Quantidade comprada | **Negativa** indica devolução (2.15%) |
| `InvoiceDate` | datetime | Data e hora da transação | Base do cálculo de Recency |
| `Price` | float | Preço unitário (£) | Valores `<= 0` removidos (0.58%) |
| `Customer ID` | float | Identificador do cliente | **22.77% nulos** — removidos (inúteis p/ RFM) |
| `Country` | str | País do cliente | 43 países; ~91% Reino Unido |

> O `Country` é usado apenas como dimensão de perfil — **não entra no clustering**.

---

## Anomalias Transacionais Identificadas (NB01)

| Anomalia | Critério | Volume | Tratamento |
|---|---|---|---|
| **Customer ID nulo** | `Customer ID` ausente | 243.007 (22.77%) | Removido — sem cliente, sem RFM |
| **Devoluções** | `Quantity < 0` | 22.950 (2.15%) | Removido do RFM, capturado como flag |
| **Cancelamentos** | `Invoice` inicia com `C` | 19.494 (1.83%) | Removido (≈ mesmas linhas das devoluções) |
| **Price inválido** | `Price <= 0` | 6.207 (0.58%) | Removido — ajustes contábeis/erros |
| **Outliers extremos** | `Quantity` ±80.995 | poucos | Suavizados pela transformação log |

---

## Features RFM Derivadas (criadas no NB02)

A tabela RFM é construída **agregando as transações por cliente**. É o coração
do projeto — transforma ~805 mil transações limpas em 5.878 clientes.

| Feature | Fórmula | Interpretação | Importância (surrogate) |
|---|---|---|---|
| `recency` | `(data_ref − última compra).days` | Dias desde a última compra — **↓ é melhor** | 32.8% |
| `frequency` | `nunique(Invoice)` por cliente | Nº de compras distintas — **↑ é melhor** | 30.1% |
| `monetary` | `sum(Quantity × Price)` por cliente | Total gasto (£) — **↑ é melhor** | 37.1% |
| `n_devolucoes` | contagem de devoluções por cliente | Flag de perfil — **não entra no clustering** | — |

> **data_ref** = data da última transação + 1 dia (`2011-12-10`). Evita Recency=0
> para o cliente mais recente.

> **Decisão sobre devoluções (Opção B + flag):** as devoluções são removidas do
> cálculo de Monetary (mantendo-o sempre positivo para a transformação log
> funcionar), mas a contagem por cliente é guardada como feature de **perfil** —
> permitindo o insight de que devolução correlaciona com engajamento, não churn.

---

## Análise Estatística do RFM (NB02)

### Assimetria e Normalidade

| Variável | Skewness (bruto) | Skewness (pós-log) | Shapiro-Wilk |
|---|---|---|---|
| `recency` | 0.89 | −0.49 | rejeita normalidade (p≈0) |
| `frequency` | 12.64 | 1.00 | rejeita normalidade (p≈0) |
| `monetary` | 25.31 | **0.27** | rejeita normalidade (p≈0) |

> A assimetria extrema (skewness 25 no monetary) justifica estatisticamente a
> transformação `log1p` antes do clustering. Após o log, todas as features ficam
> praticamente simétricas.

### Correlação Spearman entre R, F, M

| Par | ρ (rho) | Leitura |
|---|---|---|
| `frequency × monetary` | **0.859** | Quem compra mais vezes gasta mais (não independentes) |
| `recency × frequency` | −0.561 | Quem comprou recente compra com mais frequência |
| `recency × monetary` | −0.511 | Quem comprou recente gasta mais |

> A correlação F×M de 0.86 levou à avaliação de PCA no NB03 (PC1 retém 76%).

---

## Pré-processamento aplicado no Pipeline (NB02–NB03)

### Preprocessor (`pipeline_final.joblib`)

| Etapa | Transformação | Detalhes |
|---|---|---|
| `recency`, `frequency`, `monetary` | `FunctionTransformer(np.log1p)` | Corrige a log-normalidade |
| (mesmas features) | `StandardScaler` | Média 0, desvio 1 — após o log |
| `n_devolucoes` | `remainder='drop'` | Descartada do clustering (só perfil) |

> O `log1p → StandardScaler` vive **dentro** do pipeline. O artefato recebe RFM
> cru e aplica a transformação internamente: `pipeline.predict(RFM_cru)`.

---

## Decisões de Modelagem (NB03–NB04)

| Decisão | Escolha | Justificativa |
|---|---|---|
| Arquitetura | KMeans nas 3 features RFM | Interpretabilidade > redução dimensional marginal |
| PCA | Apenas para visualização | PC1+PC2 retêm 95% — projeção 2D fiel |
| Nº de clusters | **k=4** | Métricas apontaram k=2 (trivial); k=4 alinha às personas RFM |
| Algoritmo final | KMeans vs **DBSCAN** | DBSCAN sofre com densidade variável do RFM |

---

## As 4 Personas RFM (NB05)

| Cluster | Persona | Perfil (medianas) | Participação | Ação de Negócio |
|---|---|---|---|---|
| C0 | **Campeões** | R=16, F=13, M=£5.127 | 20% clientes · 74% receita | Fidelizar e recompensar (VIP) |
| C1 | **Perdidos** | R=404, F=1, M=£284 | 34% clientes · 3.6% receita | Reativação de baixo custo |
| C2 | **Em Risco** | R=185, F=5, M=£1.509 | 25% clientes · 16.5% receita | Retenção urgente (maior ROI) |
| C3 | **Recentes/Promissores** | R=24, F=3, M=£743 | 21% clientes · 6.1% receita | Nutrir 2ª/3ª compra |

> **Validação estatística (Kruskal-Wallis):** os 4 clusters diferem
> significativamente em R, F e M (H > 4.250, p≈0). A segmentação captura
> diferenças reais, não ruído amostral.

### Devoluções por Persona (a flag de perfil)

| Persona | % que devolveu | Devoluções médias |
|---|---|---|
| Campeões | 82.5% | 10.5 |
| Em Risco | 54.7% | 2.6 |
| Recentes/Promissores | 30.6% | 1.0 |
| Perdidos | 17.6% | 0.5 |

> A taxa de devolução acompanha o engajamento — quem compra mais devolve mais
> (em proporção e volume). Não é sinal de insatisfação, e sim de atividade.

---

## Métricas do Modelo Final (NB05)

| Parâmetro | Valor | Descrição |
|---|---|---|
| Algoritmo | KMeans | k=4 · n_init=10 · random_state=42 |
| Silhouette | 0.365 | Coesão/separação dos clusters |
| Davies-Bouldin | 0.930 | Razão de dispersão (↓ melhor) |
| Calinski-Harabasz | 5.062 | Razão de variância (↑ melhor) |
| Inércia | 4.918.64 | Soma das distâncias intra-cluster |
| Surrogate (fidelidade) | 90.6% | DecisionTree reproduz as fronteiras |
| Regra-raiz do surrogate | `recency <= 64.5` | Separa clientes ativos de inativos |

> **Filosofia da segmentação:** o objetivo não é o ótimo estatístico (que seria
> k=2, divisão trivial bom/ruim), mas a **acionabilidade de negócio**. As 4
> personas mapeiam estratégias de CRM distintas e mensuráveis.
