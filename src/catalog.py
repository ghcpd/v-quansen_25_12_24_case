"""Catalog accessors backed by JSON data."""
import json
from pathlib import Path
from decimal import Decimal
from typing import Dict, Any

from src import money

_DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "products.json"
_catalog_cache: Dict[str, Dict[str, Any]] | None = None


def _load_catalog() -> Dict[str, Dict[str, Any]]:
    with _DATA_PATH.open("r", encoding="utf-8") as f:
        raw = json.load(f)
    catalog: Dict[str, Dict[str, Any]] = {}
    for product in raw:
        catalog[product["id"]] = {
            "id": product["id"],
            "name": product["name"],
            "price": money.to_decimal(product["price"]),
            "weight": money.to_decimal(product["weight"]),
        }
    return catalog


def get_product(product_id: str) -> Dict[str, Any]:
    global _catalog_cache
    if _catalog_cache is None:
        _catalog_cache = _load_catalog()
    try:
        return _catalog_cache[product_id]
    except KeyError as exc:  # pragma: no cover - defensive
        raise KeyError(f"Unknown product id: {product_id}") from exc
