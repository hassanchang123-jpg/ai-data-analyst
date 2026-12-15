
import pandas as pd


def generate_inventory_report(df):

    report = []

    total_products = len(df)

    total_stock = df["Stock"].sum()

    total_inventory_value = df["Stock Value"].sum()

    critical_products = (
        df["Stock Status"] == "Critical"
    ).sum()

    low_stock_products = (
        df["Stock Status"] == "Low Stock"
    ).sum()

    out_of_stock_products = (
        df["Stock Status"] == "Out of Stock"
    ).sum()

    healthy_products = (
        df["Stock Status"] == "Healthy"
    ).sum()

    report.append("AI INVENTORY BUSINESS REPORT")
    report.append("=" * 40)

    report.append(f"Total Products: {total_products}")
    report.append(f"Total Stock Units: {total_stock:,.0f}")

    report.append(
        f"Total Inventory Value: {total_inventory_value:,.2f}"
    )

    report.append(f"Critical Products: {critical_products}")
    report.append(f"Low Stock Products: {low_stock_products}")
    report.append(f"Out of Stock Products: {out_of_stock_products}")
    report.append(f"Healthy Products: {healthy_products}")

    return "\n".join(report)

def generate_business_recommendations(df):

    recommendations = []

    critical = df[df["Stock Status"] == "Critical"]

    low_stock = df[df["Stock Status"] == "Low Stock"]

    recommendations.append("BUSINESS RECOMMENDATIONS")
    recommendations.append("=" * 40)

    if not critical.empty:
        recommendations.append(
            f"URGENT: {len(critical)} products need immediate restocking."
        )

    if not low_stock.empty:
        recommendations.append(
            f"WARNING: {len(low_stock)} products have low stock."
        )

    restock = df[
        df["Stock Status"].isin(["Critical", "Low Stock"])
    ].copy()

    restock["Recommended Order"] = (
        50 - restock["Stock"]
    ).clip(lower=0)

    if not restock.empty:
        recommendations.append("")
        recommendations.append("RESTOCKING PLAN")

        for _, product in restock.iterrows():
            recommendations.append(
                f"{product['Name']}: Order "
                f"{int(product['Recommended Order'])} units."
            )

    else:
        recommendations.append(
            "All products have sufficient stock."
        )

    return "\n".join(recommendations)
