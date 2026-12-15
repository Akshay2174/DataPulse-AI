
from src.ingestion import load_sales_data
from src.validation import validate_sales_data

sales_df = load_sales_data()

if sales_df is not None:
    try:
        validate_sales_data(sales_df)

        total_revenue = (
            sales_df["quantity"] * sales_df["price"]
        ).sum()

        print("Total Revenue:", total_revenue)

    except ValueError as error:
        print("Data validation failed:", error)
