
import pandas as pd
from datetime import datetime,timedelta
from pathlib import Path

def transform_data(file_path):
    root = Path(__file__).resolve().parent.parent
    
    output_dir = root / "data" / "processed"
    
    # Ensure the output directory exists
    output_dir.mkdir(parents=True, exist_ok=True)
    # Load the data using the path passed from Extract
    df = pd.read_csv(file_path)

    #Fix the created_at column to datetime
    df["created_at"] = pd.to_datetime(df["created_at"])
    # Filter last 1 hour records
    threshold = datetime.now(datetime.timezone.utc) - timedelta(hours=1)
    filtered_data = df[df["created_at"].dt.tz_localize(None) > threshold].copy()

    # Extract year, month, day for partitioning
    filtered_data['year'] = filtered_data['created_at'].dt.year
    filtered_data['month'] = filtered_data['created_at'].dt.month
    filtered_data['day'] = filtered_data['created_at'].dt.day
    
    #  Saved the transformed data and return the new path
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = output_dir / f"transformed_events_{timestamp}.csv"
    filtered_data.to_csv(str(output_file), index=False)
    
    return str(output_file)