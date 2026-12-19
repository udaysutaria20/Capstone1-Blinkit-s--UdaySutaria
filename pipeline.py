
import pandas as pd

# Input file names
RAW_FILE = "orders_raw.csv"
STORE_FILE = "dark_stores.csv"


def clean(raw, stores):
    """Remove duplicates and test orders, then add city and cluster."""

    data = raw.drop_duplicates().copy()
    data = data.drop(columns=["city", "cluster"], errors="ignore")

    data = data[data["customer_id"] != "test_01"].copy()

    data = data.merge(
        stores[["store_id", "city", "cluster"]],
        on="store_id",
        how="left"
    )

    return data


def check(raw, cleaned):
    """Print the data-cleaning reconciliation."""

    print("\\nD3 - DATA CLEANING RECONCILIATION")

    duplicates = len(raw) - len(raw.drop_duplicates())
    test_records = len(raw.drop_duplicates()) - len(cleaned)

    print("Raw rows:", len(raw))
    print("Duplicates removed:", duplicates)
    print("Test records removed:", test_records)
    print("Clean rows:", len(cleaned))
    print("Cancelled orders:", (cleaned["status"] == "cancelled").sum())
    print("Delivered orders:", (cleaned["status"] == "delivered").sum())


def summarize(cleaned):
    """Print overall, city-wise and worst-cluster SLA compliance."""

    delivered = cleaned[
        cleaned["status"] == "delivered"
    ].copy()

    delivered["on_time"] = (
        delivered["delivery_minutes"] <= 10
    )

    print("\\nD3 - OVERALL SLA COMPLIANCE")

    total = len(delivered)
    on_time = delivered["on_time"].sum()

    print("Delivered orders:", total)
    print("On-time orders:", on_time)
    print("Compliance:", round(on_time / total * 100, 2), "%")

    print("\\nD3 - CITY-WISE SLA COMPLIANCE")

    city_result = delivered.groupby("city").agg(
        delivered_orders=("order_id", "count"),
        on_time_orders=("on_time", "sum")
    )

    city_result["compliance_pct"] = (
        city_result["on_time_orders"] /
        city_result["delivered_orders"] * 100
    )

    print(city_result.round(2))

    print("\\nD3 - WORST CLUSTER")

    cluster_result = delivered.groupby(
        ["city", "cluster"]
    ).agg(
        delivered_orders=("order_id", "count"),
        on_time_orders=("on_time", "sum")
    )

    cluster_result["compliance_pct"] = (
        cluster_result["on_time_orders"] /
        cluster_result["delivered_orders"] * 100
    )

    print(cluster_result.sort_values(
        "compliance_pct"
    ).head(1).round(2))


def main():
    raw = pd.read_csv(RAW_FILE)
    stores = pd.read_csv(STORE_FILE)

    cleaned = clean(raw, stores)

    check(raw, cleaned)

    cleaned.to_csv("orders_clean.csv", index=False)

    summarize(cleaned)


if __name__ == "__main__":
    main()
