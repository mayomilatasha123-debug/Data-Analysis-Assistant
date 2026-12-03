from dataclasses import FrozenInstanceError

import pytest

from src.config import Settings


def test_table_path():
    assert Settings().table_path("orders").name == "olist_orders_dataset.csv"


def test_unknown_table():
    with pytest.raises(KeyError):
        Settings().table_path("nope")


def test_settings_are_frozen():
    with pytest.raises(FrozenInstanceError):
        Settings().row_limit = 5
