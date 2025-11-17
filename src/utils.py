"""
utils.py

Funções auxiliares para o projeto:
- Limpeza de outliers
- Geração de resumos numéricos
- Criação de gráficos principais

Autor: Ernane Nascimento
"""

from typing import Dict

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# ==========================
# 1. Tratamento de Outliers
# ==========================

def tratar_outliers_desvio_padrao(
    df: pd.DataFrame,
    coluna: str,
    multiplicador: float = 3.0
) -> pd.DataFrame:
    """
    Remove outliers de uma coluna numérica com base em múltiplos
    do desvio padrão em relação à média.

    Parâmetros
    ----------
    df : pd.DataFrame
        DataFrame de entrada.
    coluna : str
        Nome da coluna numérica a ser analisada.
    multiplicador : float, opcional
        Quantos desvios padrão acima da média serão considerados limite.
        Padrão = 3.0.

    Retorno
    -------
    pd.DataFrame
        Novo DataFrame sem os outliers da coluna especificada.
    """
    df_result = df.copy()

    media = df_result[coluna].mean()
    desvio = df_result[coluna].std()

    limite_superior = media + multiplicador * desvio

    df_result = df_result[df_result[coluna] < limite_superior]

    return df_result


# =====================
# 2. Resumo de Métricas
# =====================

def gerar_resumo_vendas(df: pd.DataFrame) -> Dict[str, float]:
    """
    Gera um dicionário com métricas básicas de vendas.

    Espera que o DataFrame possua as colunas:
    - 'Valor_Total'
    - 'Quantidade'
    - 'Produto' (categórica)

    Parâmetros
    ----------
    df : pd.DataFrame
        DataFrame já limpo, com coluna 'Valor_Total'.

    Retorno
    -------
    dict
        Dicionário com faturamento total, ticket médio,
        quantidade total vendida e produto mais vendido.
    """
    if "Valor_Total" not in df.columns:
        raise ValueError("O DataFrame precisa ter a coluna 'Valor_Total'.")

    faturamento_total = df["Valor_Total"].sum()
    ticket_medio = df["Valor_Total"].mean()
    qtd_total = df["Quantidade"].sum()

    produto_mais_vendido = (
        df.groupby("Produto")["Quantidade"]
        .sum()
        .sort_values(ascending=False)
        .index[0]
    )

    resumo = {
        "faturamento_total": float(faturamento_total),
        "ticket_medio": float(ticket_medio),
        "quantidade_total": float(qtd_total),
        "produto_mais_vendido": produto_mais_vendido,
    }

    return resumo


# =============================
# 3. Funções de Visualização
# =============================

def plot_receita_por_categoria(df: pd.DataFrame) -> None:
    """
    Plota um gráfico de barras com a receita por categoria.

    Espera colunas:
    - 'Categoria'
    - 'Valor_Total'
    """
    receita_por_categoria = (
        df.groupby("Categoria")["Valor_Total"]
        .sum()
        .sort_values(ascending=False)
    )

    receita_por_categoria.plot(kind="bar")
    plt.title("Receita total por categoria")
    plt.xlabel("Categoria")
    plt.ylabel("Receita (R$)")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.show()


def plot_quantidade_por_produto(df: pd.DataFrame) -> None:
    """
    Plota um gráfico de barras horizontais com a quantidade vendida por produto.

    Espera colunas:
    - 'Produto'
    - 'Quantidade'
    """
    quantidade_por_produto = (
        df.groupby("Produto")["Quantidade"]
        .sum()
        .sort_values(ascending=False)
    )

    quantidade_por_produto.plot(kind="barh")
    plt.title("Quantidade vendida por produto")
    plt.xlabel("Quantidade vendida")
    plt.ylabel("Produto")
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.show()


def plot_faturamento_diario(df: pd.DataFrame) -> None:
    """
    Plota a série temporal do faturamento diário.

    Espera colunas:
    - 'Data_Pedido' (datetime)
    - 'Valor_Total'
    """
    vendas_por_dia = (
        df.set_index("Data_Pedido")
        .resample("D")["Valor_Total"]
        .sum()
    )

    vendas_por_dia.plot(kind="line", marker="o", linestyle="-")
    plt.title("Faturamento diário - TechStore (dados simulados)")
    plt.xlabel("Data do pedido")
    plt.ylabel("Faturamento (R$)")
    plt.grid(True)
    plt.tight_layout()
    plt.show()


def plot_status_entrega(df: pd.DataFrame) -> None:
    """
    Plota um gráfico de pizza com a distribuição do status de entrega.

    Espera coluna:
    - 'Status_Entrega'
    """
    status_counts = df["Status_Entrega"].value_counts()

    plt.pie(
        status_counts,
        labels=status_counts.index,
        autopct="%1.1f%%",
        startangle=180,
    )
    plt.title("Distribuição do status de entrega")
    plt.tight_layout()
    plt.show()
