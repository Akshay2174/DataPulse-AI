
def clean_sales_data(df):

    cleaned_df = df.copy()

    text_columns = ["product", "category", "region"]

    for column in text_columns:
        cleaned_df[column] = cleaned_df[column].str.strip()
        
    cleaned_df = cleaned_df.dropna(subset=["order_id", "product", "quantity", "price"])
    return cleaned_df
