import pandas as pd

def load_and_aggregate(cost_url, revenue_url, output="daily_campaign_report.csv", date_from=None, date_to=None):
    # Load
    cost = pd.read_csv(cost_url)
    revenue = pd.read_csv(revenue_url)

    # Convert data_date to datetime
    cost["data_date"] = pd.to_datetime(cost["data_date"])
    revenue["data_date"] = pd.to_datetime(revenue["data_date"])

    # Optional date filter
    if date_from:
        cost = cost[cost["data_date"] >= pd.to_datetime(date_from)]
        revenue = revenue[revenue["data_date"] >= pd.to_datetime(date_from)]
    if date_to:
        cost = cost[cost["data_date"] <= pd.to_datetime(date_to)]
        revenue = revenue[revenue["data_date"] <= pd.to_datetime(date_to)]

    # Group by date & campaign
    c = cost.groupby(["data_date","campaign_id","campaign_name"]).agg(
        total_cost=("cost","sum"),
        total_clicks=("clicks","sum")
    )
    r = revenue.groupby(["data_date","campaign_id"]).agg(
        total_revenue=("revenue","sum")
    )

    # Join
    df = c.join(r, on=["data_date","campaign_id"], how="outer").fillna(0)

    # Calculations
    df["total_profit"] = df["total_revenue"] - df["total_cost"]
    df["avg_cpc"] = df["total_cost"] / df["total_clicks"].replace(0,1)
    uv = df["total_revenue"] / df["total_clicks"].replace(0,1)
    cpc = df["total_cost"] / df["total_clicks"].replace(0,1)
    df["total_roi"] = uv / cpc

    # Export
    df.reset_index().to_csv(output, index=False)
    return df

# Run
df = load_and_aggregate(
    "https://s3.amazonaws.com/frontstory-test-data/server-side/cost_1.csv",
    "https://s3.amazonaws.com/frontstory-test-data/server-side/revenue_1.csv"
)

print(df.head())
