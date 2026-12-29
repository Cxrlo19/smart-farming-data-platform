import pandas as pd
from pathlib import Path


def ingest_data(file_path: Path) -> pd.DataFrame:
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    df = pd.read_csv(file_path)

    print(f"Ingested {len(df)} records.")

    return df