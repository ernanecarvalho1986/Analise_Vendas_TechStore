# 📊 TechStore Sales Analysis — Synthetic Data Project  
### Análise completa de dados de vendas com Pandas, NumPy, Matplotlib e Seaborn  
**Autor:** Ernane Nascimento  
**Linguagem:** Python  
**Ferramentas:** Pandas, NumPy, Matplotlib, Seaborn, Jupyter Notebook  

---

# 🇧🇷 Visão Geral do Projeto

Este projeto simula um banco de dados de vendas de um e-commerce fictício chamado **TechStore**, criado com o objetivo de praticar:

- ✔️ Geração de dados sintéticos  
- ✔️ Inserção proposital de problemas frequentes (NaN, duplicatas, tipos incorretos, outliers)  
- ✔️ Limpeza e pré-processamento profissional  
- ✔️ Análise Exploratória de Dados (EDA)  
- ✔️ Criação de atributos (feature engineering)  
- ✔️ Visualização e extração de insights de negócio  

O projeto foi desenvolvido em um fluxo completo, semelhante ao que acontece no mercado ao trabalhar com dados brutos, sujos e inconsistentes.

---

## 🎯 Problema de Negócio

A TechStore deseja analisar o desempenho das vendas, porém o conjunto de dados apresenta:

- Valores ausentes em colunas essenciais  
- Linhas duplicadas  
- Erros de digitação em valores numéricos  
- Tipos incorretos (strings onde deveriam ser números)  
- Outliers severos na quantidade de produtos vendidos  

Esses problemas impedem análises confiáveis e decisões baseadas em dados.

---

## 🎯 Objetivos

- Criar um dataset realista simulando um ambiente de e-commerce  
- Aplicar técnicas reais de **limpeza de dados**  
- Extrair métricas como:
  - Receita total  
  - Receita por categoria  
  - Produto mais vendido  
  - Tendência de vendas ao longo do tempo  
- Criar visualizações claras para suportar decisões de negócio  

---

## ✔️ Critérios de Sucesso

O projeto é considerado bem-sucedido quando:

- O dataset final está limpo (sem duplicatas e sem NaN críticos)  
- Todos os tipos de dados foram corrigidos  
- Outliers foram identificados e tratados corretamente  
- Pelo menos quatro gráficos foram gerados  
- Insights consistentes foram extraídos  

---

# 🧠 Principais Insights Encontrados

Alguns exemplos (os números variam conforme a simulação):

- A categoria com maior receita foi **Computadores**.  
- O produto com maior volume de vendas foi **Laptop Gamer**.  
- A tendência de vendas mostra picos semanais.  
- Aproximadamente X% dos pedidos foram entregues, Y% estão em transporte e Z% foram cancelados.  

(Os valores exatos aparecem no notebook final.)

---

# 🛠 Tecnologias Utilizadas

- **Python 3.10+**
- **NumPy**
- **Pandas**
- **Matplotlib**
- **Seaborn**
- **Jupyter Notebook**
- **Watermark** (para registrar versões do ambiente)

---

# 📂 Estrutura do Repositório

```text
techstore-sales-analysis/
│
├── notebooks/
│   └── analise_vendas_techstore.ipynb
│
├── src/
│   └── utils.py
│
├── data/
│   └── README_DATA.md
│
├── images/         # (opcional)
│
├── requirements.txt
│
└── README.md

1- Como Executar o Projeto

git clone https://github.com/SEU_USUARIO/techstore-sales-analysis.git
cd techstore-sales-analysis

2. Instale as dependências

pip install -r requirements.txt

3. Abra o notebook

jupyter notebook notebooks/analise_vendas_techstore.ipynb

