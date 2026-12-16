
from src.ingestion import load_sales_data
from src.validation import validate_sales_data
from src.transformation import transform_sales_data
from src.transformation import calculate_monthly_revenue
from src.cleaning import clean_sales_data
from src.quality import separate_valid_and_invalid_records
from src.quarantine import save_quarantined_records
from src.database import get_db_connection
from src.database import insert_sales_data

sales_df = load_sales_data()

if sales_df is not None:
    try:
        sales_df = clean_sales_data(sales_df)

        valid_df, invalid_df = separate_valid_and_invalid_records(sales_df)
        save_quarantined_records(invalid_df)
        print("\nData Quality Report:")
        print("Total Records:", len(sales_df))
        print("Valid Records:", len(valid_df))
        print("Invalid Records:", len(invalid_df))

        validate_sales_data(valid_df)

        sales_df = transform_sales_data(valid_df)
        insert_sales_data(sales_df)
        total_revenue = (
            sales_df["quantity"] * sales_df["price"]
        ).sum()

        print("Total Revenue:", total_revenue)
        print("\nMonthly Revenue:")
        print(calculate_monthly_revenue(sales_df))

    except ValueError as error:
        print("Data validation failed:", error)

    try:
        connection = get_db_connection()

        if connection.is_connected():
            print("MySQL connection successful!")

        connection.close()

    except Exception as error:
        print("Database connection failed:", error)
