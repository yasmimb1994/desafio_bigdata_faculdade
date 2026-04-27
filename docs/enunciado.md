# Enunciado do Desafio

## Contexto

Uma empresa de comercio eletronico, a FashionHub Brasil, lida diariamente com
um grande volume de dados transacionais de clientes. O setor de Marketing
precisa analisar visualizacoes de produtos, adicoes ao carrinho e compras, mas
os processos manuais e sistemas legados nao acompanham a velocidade de geracao
dos dados.

## Objetivo

Desenvolver uma pipeline de analise em Python utilizando NumPy, Pandas e
Matplotlib para processar um arquivo CSV simulado com atividades de clientes.

## Estrutura do CSV

O arquivo `data/raw/dados_transacionais.csv` deve conter:

- `ID_Transacao`
- `ID_Cliente`
- `Data_Hora`
- `Tipo_Atividade`: Compra, Visualizacao ou Carrinho
- `Produto`
- `Valor`

## Produtos Utilizados

### Feminino

- Vestido Floral
- Blusa Basica
- Calca Jeans Skinny

### Masculino

- Camiseta Oversized
- Calca Chino
- Jaqueta Jeans

### Calcados

- Tenis Casual
- Bota Couro
- Sandalia Feminina

### Acessorios

- Bolsa Tote
- Oculos de Sol
- Relogio Digital

## Tarefas

1. Justificar tecnicamente o uso de Pandas DataFrames e NumPy Arrays em relacao
   a listas tradicionais do Python.
2. Carregar o CSV e processar os dados de forma vetorizada.
3. Calcular o volume total de vendas considerando apenas registros de compra.
4. Determinar os 10 produtos mais visualizados.
5. Calcular o valor medio das compras por hora do dia.
6. Gerar graficos para apoiar a interpretacao do time de Marketing.

## Produto Final

Memorial Analitico estruturado em:

- Analise da Situacao
- Decisoes Tecnicas
- Implementacao
- Resultados
