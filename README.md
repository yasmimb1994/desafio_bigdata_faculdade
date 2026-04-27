# Desafio Profissional - Programacao para Big Data

Projeto desenvolvido para o desafio profissional da disciplina de Programacao
para Big Data. A solucao simula uma pipeline de analise para uma plataforma de
comercio eletronico, processando atividades de clientes da FashionHub Brasil.

## Objetivo

Utilizar Python, NumPy, Pandas e Matplotlib para analisar dados transacionais de
clientes, calculando indicadores relevantes para o time de Marketing:

- volume total de vendas;
- ranking dos 10 produtos mais visualizados;
- valor medio das compras por hora do dia;
- graficos de apoio a interpretacao dos resultados.

## Estrutura

```text
.
├── data/
│   ├── raw/
│   │   └── dados_transacionais.csv
│   └── processed/
│       ├── resumo_metricas.csv
│       ├── top_10_produtos_visualizados.csv
│       └── valor_medio_compras_por_hora.csv
├── docs/
│   ├── enunciado.md
│   └── memorial_analitico.md
├── notebooks/
│   └── desafio_bigdata.ipynb
├── reports/
│   └── figures/
│       ├── top_10_produtos_visualizados.png
│       └── valor_medio_compras_por_hora.png
├── src/
│   └── main.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Base de Dados

O arquivo utilizado na analise esta em `data/raw/dados_transacionais.csv` e
possui 120 registros com as colunas:

- `ID_Transacao`
- `ID_Cliente`
- `Data_Hora`
- `Tipo_Atividade`
- `Produto`
- `Valor`

## Como Executar

Crie um ambiente virtual:

```bash
python -m venv .venv
```

Ative no Windows PowerShell:

```bash
.venv\Scripts\Activate.ps1
```

Instale as dependencias:

```bash
pip install -r requirements.txt
```

Execute a pipeline:

```bash
python src/main.py
```

## Resultados Gerados

A execucao atual processou 120 registros e calculou:

- volume total de vendas: R$ 7.664,20;
- produto mais visualizado: Camiseta Oversized, com 8 visualizacoes;
- maior valor medio de compra por hora: 21h, com R$ 276,12.

Os graficos finais estao em `reports/figures/` e o memorial analitico esta em
`docs/memorial_analitico.md`. Tambem ha um notebook em
`notebooks/desafio_bigdata.ipynb` para uso em Jupyter ou Google Colab.
