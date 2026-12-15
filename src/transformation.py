
import pandas as pd


def transform_sales_data(df):

    transformed_df = df.copy()

    transformed_df["order_date"] = pd.to_datetime(
        transformed_df["order_date"]
    )

    transformed_df["total_amount"] = (
        transformed_df["quantity"] * transformed_df["price"]
    )

    return transformed_df


def calculate_monthly_revenue(df):

    monthly_revenue = (
        df.groupby(df["order_date"].dt.to_period("M"))["total_amount"]
        .sum()
    )

    return monthly_revenue
