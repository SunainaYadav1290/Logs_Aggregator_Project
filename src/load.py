import pandas as pd
import os
from datetime import datetime
from pathlib import Path

def save_as_parquet(file_path, folder_name="my_data_lake"):
    # 1. Ensure the folder exists
    # If using WSL, it's safer to use an absolute path
    root = Path(__file__).resolve().parent.parent
   
    output_dir = root / "data" / "processed"
    
    output_dir.mkdir(parents=True, exist_ok=True)
    
    
    
    df = pd.read_csv(file_path)
    
    # 3. Define the Parquet filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    parquet_file = output_dir / f"github_events_{timestamp}.parquet"
    
    # 4. Save the data
    if not df.empty:
        # Note: You need the 'pyarrow' library installed in your venv!
        df.to_parquet(str(parquet_file), engine='pyarrow', index=False)
        print(f"Successfully saved to: {parquet_file}")
        return str(parquet_file)
    else:
        print("DataFrame is empty. Nothing to save.")
        return None