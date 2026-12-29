import pandas as pd
import pytest

from src.validation import validate_data


@pytest.fixture
def valid_df():
    return pd.DataFrame({
        "humidity": [80],
        "ph": [6.5],
        "rainfall": [100],
        "soil_moisture": [20],
        "soil_type": [1],
        "growth_stage": [2],
        "water_source_type": [1]
    })


def test_valid_data(valid_df):
    validate_data(valid_df)


@pytest.mark.parametrize("column, value", [
    ("humidity", 150),
    ("ph", 15),
    ("rainfall", -1),
    ("soil_moisture", 110),
    ("soil_type", 4),
    ("growth_stage", 4),
    ("water_source_type", 4)
])
def test_invalid_data(valid_df, column, value):
    valid_df.loc[0, column] = value

    with pytest.raises(ValueError, match=column):
        validate_data(valid_df)


def test_empty_data(valid_df):
    with pytest.raises(ValueError, match="Empty dataset"):
        validate_data(valid_df.iloc[0:0])


def test_missing_values(valid_df):
    valid_df["humidity"] = float("nan")

    with pytest.raises(ValueError, match="missing_values"):
        validate_data(valid_df)


def test_duplicates(valid_df):
    duplicates = pd.concat([valid_df, valid_df])

    with pytest.raises(ValueError, match="duplicates"):
        validate_data(duplicates)