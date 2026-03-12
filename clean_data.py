import pandas as pd
from pathlib import Path
BASE_DIR = Path(__file__).parent

RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
def load_csv(file_path):
    try:
        df = pd.read_csv(file_path)
        print(f"Loaded {file_path.name} with {len(df)} rows")
        return df
    except FileNotFoundError:
        print(f"Error: {file_path} not found")
        return pd.DataFrame()
def parse_date(val):

    formats = ["%Y-%m-%d", "%d/%m/%Y", "%m-%d-%Y"]

    for fmt in formats:
        try:
            return pd.to_datetime(val, format=fmt)
        except:
            pass

    return pd.NaT

def clean_customers(df):

    print("\nCleaning customers.csv...")

    rows_before = len(df)

    # Strip whitespace from name and region
    df["name"] = df["name"].str.strip()
    df["region"] = df["region"].str.strip()

    # Standardize email to lowercase
    df["email"] = df["email"].str.lower()

    # Email validation
    df["is_valid_email"] = df["email"].str.contains("@", na=False) & df["email"].str.contains(".", na=False)

    # Parse signup_date
    df["signup_date"] = pd.to_datetime(df["signup_date"], errors="coerce")

    # Remove duplicates based on customer_id (keep latest signup_date)
    df = df.sort_values("signup_date").drop_duplicates("customer_id", keep="last")

    # Fill missing region
    df["region"] = df["region"].fillna("Unknown")

    rows_after = len(df)

    print("Rows before:", rows_before)
    print("Rows after:", rows_after)
    print("Duplicates removed:", rows_before - rows_after)

    return df
def clean_orders(df):

    print("\nCleaning orders.csv...")

    rows_before = len(df)

    # Parse order_date using custom parser
    df["order_date"] = df["order_date"].apply(parse_date)

    # Drop rows where both customer_id and order_id are null
    df = df.dropna(subset=["customer_id", "order_id"], how="all")

    # Fill missing amount using median grouped by product
    df["amount"] = df["amount"].fillna(
        df.groupby("product")["amount"].transform("median")
    )

    # Normalize status column
    status_map = {
        "done": "completed",
        "complete": "completed",
        "canceled": "cancelled"
    }

    df["status"] = df["status"].str.lower().replace(status_map)

    # Add derived column order_year_month
    df["order_year_month"] = df["order_date"].dt.strftime("%Y-%m")

    rows_after = len(df)

    print("Rows before:", rows_before)
    print("Rows after:", rows_after)

    return df

def main():

    customers = load_csv(RAW_DIR / "customers.csv")
    orders = load_csv(RAW_DIR / "orders.csv")
    products = load_csv(RAW_DIR / "products.csv")

    customers_clean = clean_customers(customers)
    orders_clean = clean_orders(orders)

    # Save cleaned files
    customers_clean.to_csv(PROCESSED_DIR / "customers_clean.csv", index=False)
    orders_clean.to_csv(PROCESSED_DIR / "orders_clean.csv", index=False)

    print("\nCleaned files saved in data/processed/")
if __name__ == "__main__":
    main()    