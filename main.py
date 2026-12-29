from pathlib import Path
from src.ingestion import ingest_data
from src.validation import validate_data
from src.transformation import transform_data
from src.storage import save_processed_data, load_to_database

def run_pipeline():
    raw_path = Path("data/raw/Crop_recommendationV2.csv")
    processed_path = Path("data/processed/crops_processed.csv")

    df = ingest_data(raw_path)
    validate_data(df)
    df = transform_data(df)
    save_processed_data(df, processed_path)
    load_to_database(df)


if __name__ == "__main__":
    run_pipeline()