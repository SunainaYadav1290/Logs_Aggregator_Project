# GitHub Event ETL Pipeline

A compact, modular ETL pipeline that fetches real-time GitHub events, processes them using Pandas, and stores them in a Parquet Data Lake format.

## 🏗 Architecture
This project follows the **Medallion Architecture**:
- **Bronze (Raw):** API data captured in CSV format.
- **Silver (Processed):** Filtered, deduplicated data with added time-dimensions (Year/Month/Day).
- **Storage:** Final output is saved as **Parquet** for optimized analytical querying.

## 🛠 Tech Stack
- **Language:** Python 3.10+
- **Data Logic:** Pandas, Pathlib
- **Orchestration:** Apache Airflow
- **Storage:** Parquet (PyArrow engine)

## 🚀 How to Run
1. Clone the repository.
2. Install dependencies: `pip install pandas pyarrow apache-airflow`
3. Place the `dags/` folder in your Airflow home.
4. Trigger the `github_logs_to_parquet` DAG from the Airflow UI.

## 📈 Key Features
- **Modern Datetime Handling:** Uses timezone-aware UTC logic.
- **Robust Pathing:** Uses `pathlib` for OS-independent file management.
- **Memory Efficient:** Uses `.copy()` to avoid `SettingWithCopy` warnings during transformation.