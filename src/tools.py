from __future__ import annotations

from pathlib import Path

import pandas as pd


class DataTools:
    def __init__(self, csv_path: Path) -> None:
        self.csv_path = csv_path
        self.dataframe = pd.read_csv(csv_path)

    def dataset_overview(self) -> str:
        return (
            f"Rows: {len(self.dataframe)}, Columns: {len(self.dataframe.columns)}, "
            f"Columns list: {', '.join(self.dataframe.columns)}"
        )

    def revenue_by_region(self) -> str:
        grouped = self.dataframe.groupby("region", as_index=False)["revenue"].sum()
        top_row = grouped.sort_values("revenue", ascending=False).iloc[0]
        return f"Top region is {top_row['region']} with revenue {top_row['revenue']:.2f}"

    def revenue_by_category(self) -> str:
        grouped = self.dataframe.groupby("category", as_index=False)["revenue"].sum()
        grouped = grouped.sort_values("revenue", ascending=False)
        return grouped.to_string(index=False)

    def top_products(self, limit: int = 5) -> str:
        grouped = self.dataframe.groupby("product_name", as_index=False)["revenue"].sum()
        grouped = grouped.sort_values("revenue", ascending=False).head(limit)
        return grouped.to_string(index=False)

    def average_revenue_per_order(self) -> str:
        avg_value = self.dataframe["revenue"].mean()
        return f"Average revenue per order is {avg_value:.2f}"
