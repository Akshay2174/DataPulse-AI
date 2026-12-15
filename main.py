
from src.ingestion import load_sales_data
from src.validation import validate_sales_data
from src.transformation import transform_sales_data
from src.transformation import calculate_monthly_revenue
from src.cleaning import clean_sales_data

sales_df = load_sales_data()

if sales_df is not None:
    try:
        sales_df = clean_sales_data(sales_df)
        validate_sales_data(sales_df)
        sales_df = transform_sales_data(sales_df)
        print("\nColumn Data Types:")
        print(sales_df.dtypes)
        print(sales_df[["order_id", "product", "total_amount"]])

        total_revenue = (
            sales_df["quantity"] * sales_df["price"]
        ).sum()

        print("Total Revenue:", total_revenue)
        print("\nMonthly Revenue:")
        print(calculate_monthly_revenue(sales_df))

    except ValueError as error:
        print("Data validation failed:", error)
