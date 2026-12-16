
def separate_valid_and_invalid_records(df):

    invalid_mask = (
        (df["quantity"] <= 0) |
        (df["price"] <= 0)
    )

    invalid_df = df[invalid_mask].copy()

    valid_df = df[~invalid_mask].copy()

    return valid_df, invalid_df
