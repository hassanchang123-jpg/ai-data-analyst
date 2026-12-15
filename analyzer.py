import pandas as pd


def load_sales_data(file_path):
    df = pd.read_csv(file_path)
    df["Revenue"] = df["Quantity"] * df["Price"]
    return df


def get_total_revenue(df):
    return df["Revenue"].sum()


def get_product_analysis(df):
    return df.groupby("Product").agg(
        Total_Quantity=("Quantity", "sum"),
        Total_Revenue=("Revenue", "sum")
    ).sort_values("Total_Revenue", ascending=False)


def get_country_analysis(df):
    return df.groupby("Country").agg(
        Total_Orders=("Product", "count"),
        Total_Quantity=("Quantity", "sum"),
        Total_Revenue=("Revenue", "sum")
    ).sort_values("Total_Revenue", ascending=False)


if __name__ == "__main__":
    sales = load_sales_data("data/sales.csv")

    print("\nTOTAL REVENUE")
    print(get_total_revenue(sales))

    print("\nPRODUCT ANALYSIS")
    print(get_product_analysis(sales))

    print("\nCOUNTRY ANALYSIS")
    print(get_country_analysis(sales))
