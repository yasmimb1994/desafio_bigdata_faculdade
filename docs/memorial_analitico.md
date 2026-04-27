# Memorial Analitico

## 1. Analise da Situacao

A FashionHub Brasil e uma empresa de comercio eletronico que recebe grande
volume de dados transacionais diariamente. Esses dados representam eventos de
clientes, como visualizacoes de produtos, adicoes ao carrinho e compras.

O problema central esta na dificuldade do setor de Marketing em transformar
esses registros em informacoes uteis de forma rapida. Processos manuais e
sistemas baseados em iteracoes tradicionais tendem a se tornar lentos quando o
volume de dados cresce, pois analisam item por item e nao aproveitam plenamente
operacoes vetorizadas em memoria.

Para este desafio, foi utilizada uma base com 120 registros representativos,
contendo as colunas `ID_Transacao`, `ID_Cliente`, `Data_Hora`,
`Tipo_Atividade`, `Produto` e `Valor`.

## 2. Decisoes Tecnicas

A solucao foi desenvolvida em Python utilizando Pandas, NumPy e Matplotlib.

O Pandas foi escolhido por oferecer DataFrames, uma estrutura tabular eficiente
para carregar, filtrar, agrupar e transformar dados. Em vez de percorrer listas
manualmente com lacos `for`, o Pandas permite aplicar filtros booleanos,
agregacoes e calculos estatisticos de forma vetorizada.

O NumPy foi utilizado como base numerica da solucao, principalmente por permitir
operacoes em arrays de maneira otimizada. Enquanto listas tradicionais do Python
armazenam objetos de forma generica, arrays NumPy trabalham com dados
homogeneos e executam calculos em blocos, com melhor aproveitamento de memoria e
desempenho.

O Matplotlib foi escolhido para gerar graficos simples e objetivos, facilitando
a comunicacao dos resultados para o time de Marketing.

## 3. Implementacao

A pipeline principal esta no arquivo `src/main.py`. O script executa as
seguintes etapas:

1. carrega o arquivo `data/raw/dados_transacionais.csv`;
2. converte a coluna `Data_Hora` para data/hora;
3. cria a coluna auxiliar `Hora`;
4. filtra apenas registros de compra para calcular vendas;
5. filtra registros de visualizacao para montar o ranking de produtos;
6. gera tabelas processadas em `data/processed/`;
7. gera graficos em `reports/figures/`.

Trecho usado para carregar e preparar os dados:

```python
data = pd.read_csv(path, parse_dates=["Data_Hora"])
data["Valor"] = pd.to_numeric(data["Valor"], errors="coerce").fillna(0.0)
data["Hora"] = data["Data_Hora"].dt.hour
```

Trecho usado para filtrar e agregar os indicadores:

```python
purchases = data.loc[data["Tipo_Atividade"] == "Compra"].copy()
views = data.loc[data["Tipo_Atividade"] == "Visualizacao"].copy()

total_sales = float(purchases["Valor"].sum())
top_viewed_products = views["Produto"].value_counts().head(10)
average_purchase_value_by_hour = purchases.groupby("Hora")["Valor"].mean().round(2)
```

Essas operacoes evitam iteracoes manuais e aproveitam a capacidade do Pandas de
processar colunas inteiras de uma vez.

## 4. Resultados

A base analisada contem 120 registros de atividade de clientes.

O volume total de vendas, considerando apenas registros com
`Tipo_Atividade = Compra`, foi de R$ 7.664,20.

O ranking dos produtos mais visualizados foi:

| Produto | Visualizacoes |
| --- | ---: |
| Camiseta Oversized | 8 |
| Sandalia Feminina | 7 |
| Vestido Floral | 7 |
| Bolsa Tote | 5 |
| Blusa Basica | 5 |
| Calca Chino | 4 |
| Bota Couro | 4 |
| Calca Jeans Skinny | 3 |
| Relogio Digital | 3 |
| Tenis Casual | 3 |

O valor medio das compras por hora indicou maiores tickets medios nos horarios:

| Hora | Valor medio da compra |
| ---: | ---: |
| 21h | R$ 276,12 |
| 15h | R$ 271,90 |
| 1h | R$ 270,32 |
| 10h | R$ 235,57 |
| 20h | R$ 230,66 |

Os graficos gerados foram:

- `reports/figures/top_10_produtos_visualizados.png`
- `reports/figures/valor_medio_compras_por_hora.png`

## 5. Insights para Marketing

O produto Camiseta Oversized apresentou a maior quantidade de visualizacoes,
indicando alto interesse dos clientes. Esse produto pode ser usado em campanhas
de destaque, remarketing ou vitrines promocionais.

Sandalia Feminina e Vestido Floral tambem tiveram bom desempenho em
visualizacoes, mostrando oportunidades em categorias feminina e calcados.

Os horarios com maior valor medio de compra, especialmente 21h, 15h e 1h,
podem orientar campanhas com foco em conversao e aumento de ticket medio. Como
os dados sao simulados e representam uma amostra reduzida, a recomendacao para
um ambiente real seria repetir a analise em bases maiores e atualizar os
indicadores de forma recorrente.

## 6. Conclusao

A solucao demonstra como bibliotecas cientificas de Python podem substituir
processos manuais e iterativos por uma pipeline mais eficiente. Com Pandas e
NumPy, a analise passa a operar sobre colunas e grupos de dados, mantendo uma
abordagem mais adequada ao contexto de Big Data. Com Matplotlib, os resultados
sao comunicados de forma visual, apoiando decisoes praticas do time de
Marketing.
