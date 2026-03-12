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
def main():

    customers = load_csv(PROCESSED_DIR / "customers_clean.csv")
    orders = load_csv(PROCESSED_DIR / "orders_clean.csv")
    products = load_csv(RAW_DIR / "products.csv")

    print("\nCustomers Preview")
    print(customers.head())

    print("\nOrders Preview")
    print(orders.head())

    print("\nProducts Preview")
    print(products.head())

    # Merge orders with customers
    orders_with_customers = pd.merge(
        orders,
        customers,
        on="customer_id",
        how="left"
    )

    print("\nMerged orders_with_customers preview")
    print(orders_with_customers.head())

    # Merge products
    full_data = pd.merge(
        orders_with_customers,
        products,
        left_on="product",
        right_on="product_name",
        how="left"
    )

    print("\nFinal merged dataset preview")
    print(full_data.head())

    # Merge report
    missing_customers = full_data["name"].isna().sum()
    missing_products = full_data["product_name"].isna().sum()

    print("\nMerge Report")
    print("Orders without matching customer:", missing_customers)
    print("Orders without matching product:", missing_products)
    # Monthly Revenue Trend (completed orders only)

    completed_orders = full_data[full_data["status"] == "completed"]

    monthly_revenue = completed_orders.groupby("order_year_month")["amount"].sum().reset_index()

    print("\nMonthly Revenue Preview")
    print(monthly_revenue.head())

    monthly_revenue.to_csv(PROCESSED_DIR / "monthly_revenue.csv", index=False)
    # Top Customers (completed orders only)

    top_customers = completed_orders.groupby(
    ["customer_id", "name", "region"]
    )["amount"].sum().reset_index()

    top_customers = top_customers.rename(columns={"amount": "total_spend"})

    top_customers = top_customers.sort_values("total_spend", ascending=False).head(10)

    print("\nTop Customers Preview")
    print(top_customers)

    top_customers.to_csv(PROCESSED_DIR / "top_customers.csv", index=False)
    
    # Category Performance

    category_performance = full_data.groupby("category").agg(
    total_revenue=("amount", "sum"),
    average_order_value=("amount", "mean"),
    number_of_orders=("order_id", "count")
    ).reset_index()

    print("\nCategory Performance Preview")
    print(category_performance)

    category_performance.to_csv(PROCESSED_DIR / "category_performance.csv", index=False)

    # Regional Analysis

    regional_analysis = full_data.groupby("region").agg(
    number_of_customers=("customer_id", "nunique"),
    number_of_orders=("order_id", "count"),
    total_revenue=("amount", "sum")
   ).reset_index()

    regional_analysis["avg_revenue_per_customer"] = (
    regional_analysis["total_revenue"] / regional_analysis["number_of_customers"]
   )

    print("\nRegional Analysis Preview")
    print(regional_analysis)

    regional_analysis.to_csv(PROCESSED_DIR / "regional_analysis.csv", index=False)

if __name__ == "__main__":
    main()        