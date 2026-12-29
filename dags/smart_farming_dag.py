from airflow.sdk import dag, task
from datetime import datetime, timezone
from pathlib import Path
from datetime import timedelta, datetime, timezone

@dag(
    dag_id="smart_farming_etl",
    start_date=datetime(2026, 12, 28, tzinfo=timezone.utc),
    schedule=None,
    catchup=False,
    max_active_runs=1
)
def smart_farming_pipeline():

    @task
    def ingestion():
        from src.ingestion import ingest_data

        raw_path = Path(
            "/opt/airflow/project/data/raw/Crop_recommendationV2.csv"
        )

        df = ingest_data(raw_path)

        return str(raw_path)

    @task
    def validation(raw_path: str):
        from src.ingestion import ingest_data
        from src.validation import validate_data

        df = ingest_data(Path(raw_path))

        validate_data(df)

        return raw_path
    
    @task
    def transformation(raw_path: str):
        from src.ingestion import ingest_data
        from src.transformation import transform_data
        from src.storage import save_processed_data

        df = ingest_data(Path(raw_path))
        df = transform_data(df)

        processed_path = Path(
            "/opt/airflow/project/data/processed/crops_processed.csv"
        )

        save_processed_data(df, processed_path)

        return str(processed_path) 

    @task(retries=2, retry_delay=timedelta(minutes=1))
    def load(processed_path: str):
        import pandas as pd
        from src.storage import load_to_database

        df = pd.read_csv(processed_path)

        load_to_database(df)


    @task
    def verify_load(processed_path: str):
        import pandas as pd
        from sqlalchemy import text
        from src.database import get_engine

        expected_count = len(pd.read_csv(processed_path))

        with get_engine().connect() as connection:
            actual_count = connection.execute(
                text("SELECT COUNT(*) FROM crop_observations")
            ).scalar_one()

        if actual_count != expected_count:
            raise ValueError("Database record count mismatch")

        print(f"Verified {actual_count} database records.")

    raw_file = ingestion()
    validated_file = validation(raw_file)
    processed_file = transformation(validated_file)
    load_task = load(processed_file)

    load_task >> verify_load(processed_file)
    


smart_farming_pipeline()