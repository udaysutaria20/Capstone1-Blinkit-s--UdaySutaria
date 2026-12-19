
import pandas as pd
import os

# Move to project folder
os.chdir("/content/Blinkit-Capstone")

# Read raw orders and store details
orders = pd.read_csv("orders_raw.csv")
stores = pd.read_csv("dark_stores.csv")

# Step 1: Count raw records
raw_rows = len(orders)

# Step 2: Remove exact duplicate rows
before = len(orders)
orders = orders.drop_duplicates()
duplicates_removed = before - len(orders)

# Step 3: Remove test records
before = len(orders)
orders = orders[orders["customer_id"] != "test_01"]
test_records_removed = before - len(orders)

# Step 4: Remove the original city column
orders = orders.drop(columns=["city"])

# Step 5: Add correct city and cluster using store_id
orders = orders.merge(
    stores[["store_id", "city", "cluster"]],
    on="store_id",
    how="left"
)

# Step 6: Count cancelled and delivered orders
cancelled = (orders["status"] == "cancelled").sum()
delivered = (orders["status"] == "delivered").sum()

# Step 7: Save cleaned data
orders.to_csv("orders_clean.csv", index=False)

# Step 8: Print reconciliation table
reconciliation = pd.DataFrame({
    "Metric": [
        "Raw rows",
        "Duplicates removed",
        "Test records removed",
        "Clean rows",
        "Cancelled orders",
        "Delivered orders"
    ],
    "Count": [
        raw_rows,
        duplicates_removed,
        test_records_removed,
        len(orders),
        cancelled,
        delivered
    ]
})

print("A1 - DATA CLEANING RECONCILIATION")
print(reconciliation.to_string(index=False))

print("\nCleaned file saved: orders_clean.csv")
print("Final columns:", list(orders.columns))
