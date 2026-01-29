import pandas as pd
import requests
from datetime import datetime 
from pathlib import Path


def extract_data():
    root = Path(__file__).resolve().parent.parent
    output_dir = root / "data" / "raw"
    output_dir.mkdir(parents=True, exist_ok=True)

    url = "https://api.github.com/events"
    headers = {'Accept': 'application/vnd.github.v3+json'}
    
    response = requests.get(url, headers=headers,timeout=10)
    if response.status_code != 200:
        response.raise_for_status()
        raise Exception(f"GitHub API failed: {response.status_code}")
        
    df = pd.json_normalize(response.json())

    
    

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = output_dir / f"github_events_{timestamp}.csv"

    df.to_csv(str(file_path), index=False)
    print(f"File saved to {file_path}") 
    return str(file_path)
if __name__ == "__main__":
      extract_data()