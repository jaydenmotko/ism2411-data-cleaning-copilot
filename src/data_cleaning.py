# This script cleans a messy sales dataset by fixing column names,
# removing whitespace, handling missing values, and removing invalid rows.

import pandas as pd


# Load the raw CSV file into a pandas DataFrame.
# This function reads the dataset so it can be cleaned.
def load_data(file_path: str):
    df = pd.read_csv(file_path)
    return df


# Standardize column names by converting them to lowercase
# and replacing spaces with underscores for consistency.
def clean_column_names(df):
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )
    return df


# Handle missing values in price and quantity columns.
# Missing values can cause errors during analysis,
# so rows with missing data are removed.
def handle_missing_values(df):

    # Remove whitespace from text columns
    if "product_name" in df.columns:
        df["product_name"] = df["product_name"].astype(str).str.strip()

    if "category" in df.columns:
        df["category"] = df["category"].astype(str).str.strip()

    # Drop rows with missing price or quantity
    if "price" in df.columns and "quantity" in df.columns:
        df = df.dropna(subset=["price", "quantity"])

    return df


# Remove rows with invalid values such as negative prices
# or negative quantities because these are likely data entry errors.
def remove_invalid_rows(df):

    # Convert values to numeric in case there are text errors
    if "price" in df.columns:
        df["price"] = pd.to_numeric(df["price"], errors="coerce")

    if "quantity" in df.columns:
        df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")

    # Remove invalid rows
    if "price" in df.columns and "quantity" in df.columns:
        df = df[(df["price"] >= 0) & (df["quantity"] >= 0)]

    return df


if __name__ == "__main__":

    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/raw/processed/sales_data_clean.csv"

    df_raw = load_data(raw_path)

    df_clean = clean_column_names(df_raw)
    df_clean = handle_missing_values(df_clean)
    df_clean = remove_invalid_rows(df_clean)

    df_clean.to_csv(cleaned_path, index=False)

    print("Cleaning complete. First few rows:")
    print(df_clean.head())