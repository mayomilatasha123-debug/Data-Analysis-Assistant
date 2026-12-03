import pandas as pd
import pytest

from src.exceptions import DataValidationError
from src.validator import Validator


@pytest.fixture
def small_df():
    return pd.DataFrame({"id": [1, 2, 3], "status": ["a", "b", None]})


def test_not_empty_passes(small_df):
    Validator(small_df, "t").check_not_empty()


def test_not_empty_fails():
    with pytest.raises(DataValidationError):
        Validator(pd.DataFrame(), "t").check_not_empty()


def test_required_columns_missing(small_df):
    with pytest.raises(DataValidationError):
        Validator(small_df, "t").check_required_columns(["id", "price"])


def test_duplicates_found():
    df = pd.DataFrame({"id": [1, 1, 2]})
    with pytest.raises(DataValidationError):
        Validator(df, "t").check_no_duplicates("id")


def test_count_missing(small_df):
    result = Validator(small_df, "t").count_missing()
    assert result["status"] == 1
    assert "id" not in result.index


def test_row_count(small_df):
    assert Validator(small_df, "t").row_count == 3
