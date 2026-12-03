import pytest

from src.data_source import CSVSource, DataSource
from src.exceptions import DataSourceError


def test_loads_csv(tmp_path):
    f = tmp_path / "a.csv"
    f.write_text("id,name\n1,x\n2,y\n")
    df = CSVSource(f).load()
    assert df.shape == (2, 2)


def test_missing_file_raises(tmp_path):
    with pytest.raises(DataSourceError):
        CSVSource(tmp_path / "nope.csv").load()


def test_cannot_create_abstract_source():
    with pytest.raises(TypeError):
        DataSource("x")


def test_repr_contains_class_name(tmp_path):
    assert "CSVSource" in repr(CSVSource(tmp_path / "a.csv"))
