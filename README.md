# Qualidade do Ar nas Capitais Brasileiras — Análise Exploratória e Classificação com Machine Learning

Projeto de Ciência de Dados desenvolvido no curso de **Tecnologia em Ciência de Dados** (Universidade Presbiteriana Mackenzie) com o objetivo de integrar dados públicos ambientais e meteorológicos, analisar padrões espaço-temporais e avaliar um modelo de classificação supervisionada para estimar categorias de qualidade do ar nas capitais brasileiras.

---

## 1. Objetivo e Escopo

Avaliar se variáveis meteorológicas e atributos temporais permitem classificar categorias de qualidade do ar respeitando a ordem cronológica dos registros, comparando o desempenho de um modelo **Random Forest** frente a um **Baseline** de classe majoritária (`most_frequent`).

* **Meta técnica:** alcançar **F1-macro $\ge$ 0,70** no conjunto de teste temporal.
* **Fontes de dados:** bases públicas do **IBAMA** (indicadores de qualidade do ar) e do **INMET** (variáveis meteorológicas e séries históricas).

---

## 2. Estrutura Sugerida do Repositório

```text
qualidade-ar-capitais/
├── data/
│   ├── raw/                  # Instruções ou amostras dos dados brutos (IBAMA / INMET)
│   └── processed/            # Bases tratadas e consolidadas para modelagem
├── notebooks/
│   ├── 01_aquisicao_integracao.ipynb
│   ├── 02_analise_exploratoria_eda.ipynb
│   ├── 03_preparacao_validacao_temporal.ipynb
│   └── 04_modelagem_random_forest_avaliacao.ipynb
├── reports/
│   ├── relatorio_tecnico_final.pdf
│   ├── apresentacao_storytelling.pptx
│   └── figuras/              # Gráficos exportados (métricas, matrizes de confusão, EDA)
├── src/
│   ├── preprocessing.py      # Funções de limpeza, padronização e engenharia de atributos
│   └── evaluation.py         # Cálculo de métricas macro e geração de matrizes de confusão
├── requirements.txt
└── README.md


