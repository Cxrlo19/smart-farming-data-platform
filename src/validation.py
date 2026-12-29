import pandas as pd


def validate_data(df: pd.DataFrame) -> None:
    if df.empty:
        raise ValueError("Empty dataset")

    validation = {
        "missing_values": not df.isna().any().any(),
        "duplicates": not df.duplicated().any(),
        "humidity": df["humidity"].between(0, 100).all(),
        "ph": df["ph"].between(0, 14).all(),
        "rainfall": df["rainfall"].ge(0).all(),
        "soil_moisture": df["soil_moisture"].between(0, 100).all(),
        "soil_type": df["soil_type"].isin([1, 2, 3]).all(),
        "growth_stage": df["growth_stage"].isin([1, 2, 3]).all(),
        "water_source_type": df["water_source_type"].isin([1, 2, 3]).all()
    }

    failed_checks = [
        name for name, result in validation.items()
        if not result
    ]

    if failed_checks:
        raise ValueError(f"Failed checks: {failed_checks}")

    print("All data quality checks passed!")