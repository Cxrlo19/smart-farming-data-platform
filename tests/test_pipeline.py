import pandas as pd
import pytest

from src.ingestion import ingest_data
from src.transformation import transform_data
from src.storage import save_processed_data


def test_ingestion(tmp_path):
    file_path = tmp_path / "test.csv"
    file_path.write_text("N,P,K\n80,40,30")

    df = ingest_data(file_path)

    assert df.shape == (1, 3)


def test_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        ingest_data(tmp_path / "missing.csv")


def test_transformation():
    df = pd.DataFrame({
        "N": [80],
        "P": [40],
        "K": [30],
        "label": ["rice"],
        "soil_type": [1],
        "growth_stage": [2],
        "water_source_type": [1]
    })

    result = transform_data(df)

    assert result["nitrogen"].iloc[0] == 80
    assert result["crop_type"].iloc[0] == "rice"
    assert result["soil_type"].iloc[0] == "Sandy"
    assert result["growth_stage"].iloc[0] == "Vegetative"
    assert result["water_source_type"].iloc[0] == "River"
    assert "N" in df.columns


def test_csv_storage(tmp_path):
    df = pd.DataFrame({"crop_type": ["rice"]})
    file_path = tmp_path / "processed.csv"

    save_processed_data(df, file_path)

    assert file_path.exists()
    pd.testing.assert_frame_equal(pd.read_csv(file_path), df)