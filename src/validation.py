
def validate_sales_data(df):

    required_columns = [
        "order_id",
        "order_date",
        "product",
        "category",
        "quantity",
        "price",
        "region"
    ]

    # 1. Check required columns
    missing_columns = set(required_columns) - set(df.columns)

    if missing_columns:
        raise ValueError(f"Missing columns: {missing_columns}")

    # 2. Check missing values
    if df[required_columns].isnull().any().any():
        raise ValueError("Sales data contains missing values")

    # 3. Check duplicate order IDs
    if df["order_id"].duplicated().any():
        raise ValueError("Duplicate order IDs found")

    # 4. Check invalid quantities and prices
    if (df["quantity"] <= 0).any() or (df["price"] <= 0).any():
        raise ValueError("Quantity and price must be positive")

    print("Data validation successful!")
    return True
