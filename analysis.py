
import pandas as pd


def main():

    df = pd.read_csv("orders_clean.csv")

    delivered = df[df["status"] == "delivered"].copy()

    delivered["order_ts"] = pd.to_datetime(delivered["order_ts"])

    delivered["on_time"] = (
        delivered["delivery_minutes"] <= 10
    )

    # A3.1 Overall SLA
    print("\nA3.1 - PANDAS OVERALL SLA")

    total = len(delivered)
    on_time = delivered["on_time"].sum()

    print("Delivered orders:", total)
    print("On-time orders:", on_time)
    print("Compliance:", round(on_time / total * 100, 2), "%")

    # A3.2 City-wise SLA
    print("\nA3.2 - PANDAS CITY-WISE SLA")

    city_result = delivered.groupby("city").agg(
        delivered_orders=("on_time", "count"),
        on_time_orders=("on_time", "sum"),
        compliance_pct=("on_time", "mean")
    )

    city_result["compliance_pct"] *= 100

    print(city_result.round(2).to_string())

    # E3 - Weekly trend extension
    print("\nE3 - WEEKLY EVENING TREND")

    delivered["hour"] = delivered["order_ts"].dt.hour

    delivered["day_part"] = delivered["hour"].apply(
        lambda h: "Evening" if 19 <= h <= 21 else "Other"
    )

    delivered["calendar_week"] = (
        delivered["order_ts"].dt.strftime("%W").astype(int)
    )

    delivered["project_week"] = (
        delivered["calendar_week"] - 43
    )

    weekly = delivered.groupby("project_week").agg(
        total_orders=("order_id", "count"),
        evening_orders=("day_part",
                        lambda x: (x == "Evening").sum()),
        evening_on_time=("on_time",
                         lambda x: x[delivered.loc[x.index, "day_part"] == "Evening"].sum()),
        other_on_time=("on_time",
                       lambda x: x[delivered.loc[x.index, "day_part"] == "Other"].sum())
    )

    weekly["evening_share_pct"] = (
        weekly["evening_orders"] / weekly["total_orders"] * 100
    )

    weekly["evening_compliance_pct"] = (
        weekly["evening_on_time"] / weekly["evening_orders"] * 100
    )

    weekly["other_orders"] = (
        weekly["total_orders"] - weekly["evening_orders"]
    )

    weekly["other_compliance_pct"] = (
        weekly["other_on_time"] / weekly["other_orders"] * 100
    )

    print(weekly[[
        "total_orders",
        "evening_orders",
        "evening_share_pct",
        "evening_compliance_pct",
        "other_compliance_pct"
    ]].round(2).to_string())

    weekly.to_csv("outputs/e3_weekly_trend.csv")

    print("\nSaved: outputs/e3_weekly_trend.csv")


if __name__ == "__main__":
    main()
