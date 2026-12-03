from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    """Project settings. Paths and limits live here, never in other code."""

    data_dir: Path = Path("data")
    db_name: str = "olist.duckdb"
    row_limit: int = 1000
    tables: dict[str, str] = field(default_factory=lambda: {
        "orders": "olist_orders_dataset.csv",
        "customers": "olist_customers_dataset.csv",
        "order_items": "olist_order_items_dataset.csv",
        "payments": "olist_order_payments_dataset.csv",
        "reviews": "olist_order_reviews_dataset.csv",
        "products": "olist_products_dataset.csv",
        "sellers": "olist_sellers_dataset.csv",
        "geolocation": "olist_geolocation_dataset.csv",
        "category_translation": "product_category_name_translation.csv",
    })

    @property
    def db_path(self) -> Path:
        """Full path of the DuckDB file."""
        return self.data_dir / self.db_name

    def table_path(self, name: str) -> Path:
        """Return the file path for a table name."""
        if name not in self.tables:
            raise KeyError(f"Unknown table: {name}")
        return self.data_dir / self.tables[name]
