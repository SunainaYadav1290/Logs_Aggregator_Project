import pandas as pd
import os
from datetime import datetime


def save_as_parquet(file_path, folder_name="my_data_lake"):
    # 1. Ensure the folder exists
    # If using WSL, it's safer to use an absolute path
    base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    full_folder_path = os.path.join(base_path, folder_name)
    
    if not os.path.exists(full_folder_path):
        os.makedirs(full_folder_path)
    
    # 2. Load the transformed CSV data
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Transform file not found at {file_path}")
    
    df = pd.read_csv(file_path)
    
    # 3. Define the Parquet filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    parquet_file_path = os.path.join(full_folder_path, f"github_events_{timestamp}.parquet")
    
    # 4. Save the data
    if not df.empty:
        # Note: You need the 'pyarrow' library installed in your venv!
        df.to_parquet(parquet_file_path, engine='pyarrow', index=False)
        print(f"Successfully saved to {parquet_file_path}")
        return parquet_file_path
    else:
        print("DataFrame is empty. Nothing to save.")
        return None