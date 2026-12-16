
from pathlib import Path


def save_quarantined_records(invalid_df):

    quarantine_dir = (
        Path(__file__).resolve().parent.parent
        / "data"
        / "quarantine"
    )

    quarantine_dir.mkdir(parents=True, exist_ok=True)

    file_path = quarantine_dir / "invalid_sales.csv"

    if invalid_df.empty:

        if file_path.exists():
            file_path.unlink()

        print("No invalid records to quarantine.")
        return

    invalid_df.to_csv(file_path, index=False)

    print(f"Quarantined records saved to: {file_path}")
