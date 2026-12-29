import pandas as pd


def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df = df.rename(columns={
        "N": "nitrogen",
        "P": "phosphorus",
        "K": "potassium",
        "label": "crop_type"
    })

    df["soil_type"] = df["soil_type"].map({
    1: "Sandy",
    2: "Loamy",
    3: "Clay"
})

    df["growth_stage"] = df["growth_stage"].map({
    1: "Seedling",
    2: "Vegetative",
    3: "Flowering"
})

    df["water_source_type"] = df["water_source_type"].map({
        1: "River",
        2: "Groundwater",
        3: "Recycled"
    })

    return df