from __future__ import annotations

import os
from pathlib import Path

import numpy as np
import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]
os.environ.setdefault("MPLCONFIGDIR", str(BASE_DIR / ".matplotlib"))

import matplotlib.pyplot as plt

RAW_DATA_PATH = BASE_DIR / "data" / "raw" / "dados_transacionais.csv"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
FIGURES_DIR = BASE_DIR / "reports" / "figures"

PRODUCT_CATALOG = {
    "Vestido Floral": 189.90,
    "Blusa Basica": 79.90,
    "Calca Jeans Skinny": 159.90,
    "Camiseta Oversized": 89.90,
    "Calca Chino": 149.90,
    "Jaqueta Jeans": 249.90,
    "Tenis Casual": 229.90,
    "Bota Couro": 319.90,
    "Sandalia Feminina": 129.90,
    "Bolsa Tote": 179.90,
    "Oculos de Sol": 99.90,
    "Relogio Digital": 199.90,
}


def generate_sample_data(path: Path, rows: int = 100, seed: int = 42) -> None:
    """Gera um CSV ficticio para permitir a reproducao da analise."""
    rng = np.random.default_rng(seed)
    products = np.array(list(PRODUCT_CATALOG.keys()))
    activity_types = np.array(["Compra", "Visualizacao", "Carrinho"])
    selected_products = rng.choice(products, size=rows)
    selected_activities = rng.choice(
        activity_types,
        size=rows,
        p=[0.28, 0.52, 0.20],
    )

    base_dates = pd.date_range(
        start="2026-04-01 08:00:00",
        periods=rows,
        freq="37min",
    )
    shuffled_dates = rng.permutation(base_dates)
    base_values = np.array([PRODUCT_CATALOG[product] for product in selected_products])
    purchase_multiplier = rng.normal(loc=1.0, scale=0.08, size=rows)
    values = np.where(
        selected_activities == "Compra",
        np.round(base_values * purchase_multiplier, 2),
        0.0,
    )

    data = pd.DataFrame(
        {
            "ID_Transacao": np.arange(1, rows + 1),
            "ID_Cliente": rng.integers(1001, 1031, size=rows),
            "Data_Hora": pd.to_datetime(shuffled_dates).strftime("%Y-%m-%d %H:%M:%S"),
            "Tipo_Atividade": selected_activities,
            "Produto": selected_products,
            "Valor": values,
        }
    ).sort_values("Data_Hora")

    path.parent.mkdir(parents=True, exist_ok=True)
    data.to_csv(path, index=False, encoding="utf-8")


def load_data(path: Path) -> pd.DataFrame:
    if not path.exists():
        generate_sample_data(path)

    data = pd.read_csv(path, parse_dates=["Data_Hora"])
    data["Valor"] = pd.to_numeric(data["Valor"], errors="coerce").fillna(0.0)
    data["Hora"] = data["Data_Hora"].dt.hour
    return data


def analyze_data(data: pd.DataFrame) -> tuple[float, pd.Series, pd.Series]:
    purchases = data.loc[data["Tipo_Atividade"] == "Compra"].copy()
    views = data.loc[data["Tipo_Atividade"] == "Visualizacao"].copy()

    total_sales = float(purchases["Valor"].sum())
    top_viewed_products = views["Produto"].value_counts().head(10)
    average_purchase_value_by_hour = purchases.groupby("Hora")["Valor"].mean().round(2)

    return total_sales, top_viewed_products, average_purchase_value_by_hour


def save_outputs(
    total_sales: float,
    top_viewed_products: pd.Series,
    average_purchase_value_by_hour: pd.Series,
) -> None:
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    pd.DataFrame(
        [{"metrica": "volume_total_vendas", "valor": round(total_sales, 2)}]
    ).to_csv(PROCESSED_DIR / "resumo_metricas.csv", index=False, encoding="utf-8")

    top_viewed_products.rename_axis("Produto").reset_index(name="Visualizacoes").to_csv(
        PROCESSED_DIR / "top_10_produtos_visualizados.csv",
        index=False,
        encoding="utf-8",
    )

    average_purchase_value_by_hour.rename_axis("Hora").reset_index(
        name="Valor_Medio_Compra"
    ).to_csv(
        PROCESSED_DIR / "valor_medio_compras_por_hora.csv",
        index=False,
        encoding="utf-8",
    )

    plot_average_purchase_value_by_hour(average_purchase_value_by_hour)
    plot_top_viewed_products(top_viewed_products)


def plot_average_purchase_value_by_hour(average_purchase_value_by_hour: pd.Series) -> None:
    plt.figure(figsize=(10, 5))
    average_purchase_value_by_hour.sort_index().plot(
        kind="line",
        marker="o",
        color="#2563eb",
    )
    plt.title("Valor medio das compras por hora")
    plt.xlabel("Hora do dia")
    plt.ylabel("Valor medio da compra (R$)")
    plt.grid(axis="y", alpha=0.25)
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "valor_medio_compras_por_hora.png", dpi=160)
    plt.close()


def plot_top_viewed_products(top_viewed_products: pd.Series) -> None:
    plt.figure(figsize=(10, 6))
    ordered = top_viewed_products.sort_values()
    ordered.plot(kind="barh", color="#16a34a")
    plt.title("Top 10 produtos mais visualizados")
    plt.xlabel("Quantidade de visualizacoes")
    plt.ylabel("Produto")
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "top_10_produtos_visualizados.png", dpi=160)
    plt.close()


def main() -> None:
    data = load_data(RAW_DATA_PATH)
    total_sales, top_viewed_products, average_purchase_value_by_hour = analyze_data(data)
    save_outputs(total_sales, top_viewed_products, average_purchase_value_by_hour)

    print(f"Registros analisados: {len(data)}")
    print(f"Volume total de vendas: R$ {total_sales:,.2f}")
    print("\nTop 10 produtos mais visualizados:")
    print(top_viewed_products.to_string())
    print("\nValor medio das compras por hora:")
    print(average_purchase_value_by_hour.to_string())


if __name__ == "__main__":
    main()
