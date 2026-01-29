
import pandas as pd
import os
from datetime import datetime,timedelta

def transform_data(file_path):
    # 1. Load the data using the path passed from Extract
    df = pd.read_csv(file_path)

    # 2. Fix Column Names (GitHub uses underscores, not spaces)
    # We use 'created_at' because that's what json_normalize produces
    df["created_at"] = pd.to_datetime(df["created_at"])
    
    # 3. Filtering Logic
    threshold = datetime.utcnow() - timedelta(hours=1)
    
    # Remove timezone info to compare with the threshold
    filtered_data = df[df["created_at"].dt.tz_localize(None) > threshold].copy()

    # 4. Create Date Columns for organization
    filtered_data['year'] = filtered_data['created_at'].dt.year
    filtered_data['month'] = filtered_data['created_at'].dt.month
    filtered_data['day'] = filtered_data['created_at'].dt.day
    
    # 5. Save the transformed data and return the new path
    output_path = file_path.replace("github_events", "transformed_events")
    filtered_data.to_csv(output_path, index=False)
    
    return output_path