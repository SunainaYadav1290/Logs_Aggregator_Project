import pandas as pd
import requests
from datetime import datetime ,timedelta
import os


def extract_data():
    url = "https://api.github.com/events"
    headers = {'Accept': 'application/vnd.github.v3+json'}
    
    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        raise Exception(f"GitHub API failed: {response.status_code}")

    df = pd.json_normalize(response.json())

    # Get the path to the "Logs Aggregator Project" folder
    # This goes up one level from src/ to the root
    root_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    output_dir = os.path.join(root_path, "data")
    
    os.makedirs(output_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = os.path.join(output_dir, f"github_events_{timestamp}.csv")

    df.to_csv(file_path, index=False)
    print(f"File saved to {file_path}") # This will show up in Airflow Logs
    return file_path
    url = "https://api.github.com/events"
    response = requests.get(url)

    if response.status_code != 200:
        raise Exception("GitHub API failed")

    data = response.json()
    df = pd.json_normalize(data)

    return df