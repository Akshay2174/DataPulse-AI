
import pandas as pd
from pathlib import Path


def load_sales_data():
    file_path = Path(__file__).resolve().parent.parent / "data" / "raw" / "sales.csv"

    try:
        sales_df = pd.read_csv(file_path)
        return sales_df

    except FileNotFoundError:
        print(f"Error: Sales file not found at {file_path}")
        return None
