import pandas as pd


def calculate_average_daily_demand(df):

    total_days = (
        pd.to_datetime(df["Date"]).max()
        - pd.to_datetime(df["Date"]).min()
    ).days + 1

    total_sold = df["Quantity"].sum()

    average_daily_demand = total_sold / total_days

    return average_daily_demand
def calculate_safety_stock(
    daily_demand_std,
    lead_time_days,
    service_factor=1.65
):

    safety_stock = (
        service_factor
        * daily_demand_std
        * (lead_time_days ** 0.5)
    )

    return round(safety_stock)
def calculate_reorder_point(
    average_daily_demand,
    lead_time_days,
    safety_stock
):

    reorder_point = (
        average_daily_demand * lead_time_days
        + safety_stock
    )

    return round(reorder_point)
def calculate_purchase_quantity(
    current_stock,
    target_stock
):

    purchase_quantity = max(
        target_stock - current_stock,
        0
    )

    return purchase_quantity
def calculate_product_daily_demand(df):

    df = df.copy()

    df["Date"] = pd.to_datetime(df["Date"])

    total_days = (
        df["Date"].max() - df["Date"].min()
    ).days + 1

    product_demand = (
        df.groupby("Product")["Quantity"].sum()
        / total_days
    )

    return product_demand.round(3)
def generate_inventory_forecast(
    sales_df,
    inventory_df,
    lead_time_days=7,
    target_stock_days=30
):

    product_demand = calculate_product_daily_demand(
        sales_df
    )

    forecast_rows = []

    for product, daily_demand in product_demand.items():

        matching_product = inventory_df[
            inventory_df["Name"].str.lower() == product.lower()
        ]

        if matching_product.empty:
            continue

        current_stock = matching_product["Stock"].sum()

        safety_stock = calculate_safety_stock(
            daily_demand * 0.5,
            lead_time_days
        )

        reorder_point = calculate_reorder_point(
            daily_demand,
            lead_time_days,
            safety_stock
        )

        target_stock = round(
            daily_demand * target_stock_days
            + safety_stock
        )

        purchase_quantity = calculate_purchase_quantity(
            current_stock,
            target_stock
        )

        if current_stock <= reorder_point:
            status = "REORDER NOW"
        else:
            status = "Stock Healthy"

        forecast_rows.append({
            "Product": product,
            "Daily Demand": daily_demand,
            "Current Stock": current_stock,
            "Safety Stock": safety_stock,
            "Reorder Point": reorder_point,
            "Forecast Status": status,
            "Recommended Purchase": purchase_quantity
        })

    return pd.DataFrame(forecast_rows)
