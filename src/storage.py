import pandas as pd
from pathlib import Path
from sqlalchemy import text
from src.database import get_engine



def save_processed_data(df: pd.DataFrame, file_path: Path) -> None:
    file_path.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(file_path, index=False)

    print(f"Processed data saved to {file_path}")


from sqlalchemy import text
from src.database import get_engine


def load_to_database(df: pd.DataFrame) -> None:
    engine = get_engine()

    with engine.begin() as connection:
        connection.execute(
            text("TRUNCATE TABLE crop_observations RESTART IDENTITY")
        )

        df.to_sql(
            name="crop_observations",
            con=connection,
            if_exists="append",
            index=False
        )

    print(f"Loaded {len(df)} records into PostgreSQL.")