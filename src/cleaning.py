
def clean_sales_data(df):

    cleaned_df = df.copy()

    text_columns = ["product", "category", "region"]

    for column in text_columns:
        cleaned_df[column] = cleaned_df[column].str.strip()

    return cleaned_df
