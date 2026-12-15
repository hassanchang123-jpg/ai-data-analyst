

import streamlit as st
from report_generator import (
    generate_inventory_report,
    generate_business_recommendations
)
import pandas as pd
from excel_report import generate_excel_report

from ai_helper import ask_ollama
from forecasting import generate_inventory_forecast

st.set_page_config(
    page_title="AI Data Analyst",
    page_icon="📊",
    layout="wide"
)

st.title("📊 AI Data Analyst")
st.write("Upload and analyse your CSV data using Python and AI.")

uploaded_file = st.file_uploader(
    "Upload your CSV file",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

else:
    df = pd.read_csv("data/sales.csv")

df.columns = df.columns.str.strip()

st.dataframe(df, use_container_width=True)

# Prepare dataset information for AI
data_context = f"""
Dataset shape: {df.shape}
Column names: {df.columns.tolist()}

Dataset summary:
{df.describe(include="all").to_string()}

Sample records:
{df.head(10).to_string(index=False)}
"""

# Sales analysis
if "Quantity" in df.columns and "Price" in df.columns:

    df["Revenue"] = df["Quantity"] * df["Price"]

    st.subheader("Sales Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Revenue", f"{df['Revenue'].sum():,.2f}")
    col2.metric("Total Orders", len(df))
    col3.metric("Units Sold", int(df["Quantity"].sum()))

    st.subheader("Revenue by Product")

    st.bar_chart(
        df.groupby("Product")["Revenue"].sum()
    )

    data_context += f"""

    Total Revenue: {df['Revenue'].sum()}
    Total Orders: {len(df)}
    Total Quantity: {df['Quantity'].sum()}

    Revenue by Product:
    {df.groupby('Product')['Revenue'].sum().to_string()}
    """

# Inventory analysis
elif "Stock" in df.columns and "Price" in df.columns:

    df["Stock"] = pd.to_numeric(
        df["Stock"], errors="coerce"
    )

    df["Price"] = pd.to_numeric(
        df["Price"], errors="coerce"
    )

    df["Stock Value"] = df["Stock"] * df["Price"]
    def classify_stock(stock):
        if stock == 0:
            return "Out of Stock"
        elif stock <= 20:
            return "Critical"
        elif stock <= 50:
            return "Low Stock"
        else:
            return "Healthy"


    df["Stock Status"] = df["Stock"].apply(classify_stock)
    st.subheader("Inventory Stock Summary")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Out of Stock",
            (df["Stock Status"] == "Out of Stock").sum()
        )

    with col2:
        st.metric(
            "Critical",
            (df["Stock Status"] == "Critical").sum()
        )

    with col3:
        st.metric(
            "Low Stock",
            (df["Stock Status"] == "Low Stock").sum()
        )

    with col4:
        st.metric(
            "Healthy",
            (df["Stock Status"] == "Healthy").sum()
        )
        st.subheader("Inventory with Stock Alerts")
    st.dataframe(df, use_container_width=True)

    st.subheader("Products Requiring Restocking")

    restock_products = df[
        df["Stock Status"].isin(["Critical", "Low Stock"])
    ].copy()

    restock_products["Recommended Order"] = (
        50 - restock_products["Stock"]
    ).clip(lower=0)

    if not restock_products.empty:
        st.dataframe(
            restock_products,
            use_container_width=True
        )
    else:
        st.success("All products have sufficient stock!")

    # Calculate reliable inventory insights
    valid_inventory = df.dropna(
        subset=["Stock", "Price"]
    ).copy()

    if not valid_inventory.empty:

        highest_stock = valid_inventory.loc[
            valid_inventory["Stock"].idxmax()
        ]

        lowest_stock = valid_inventory.loc[
            valid_inventory["Stock"].idxmin()
        ]

        highest_value = valid_inventory.loc[
            valid_inventory["Stock Value"].idxmax()
        ]

        st.subheader("🔍 Data-backed Inventory Insights")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Highest Stock",
            f"{highest_stock['Stock']:,.0f}"
        )

        col2.metric(
            "Lowest Stock",
            f"{lowest_stock['Stock']:,.0f}"
        )

        col3.metric(
            "Highest Stock Value",
            f"{highest_value['Stock Value']:,.2f}"
        )

        st.write(
            "**Product with highest stock:**",
            highest_stock.get("Name", "Unknown")
        )

        st.write(
            "**Product with lowest stock:**",
            lowest_stock.get("Name", "Unknown")
        )

        st.write(
            "**Most valuable product:**",
            highest_value.get("Name", "Unknown")
        )

        # Give actual calculated results to Qwen
        data_context += f"""

        VERIFIED PYTHON CALCULATIONS:

        Highest stock product:
        {highest_stock.get('Name', 'Unknown')}
        Stock: {highest_stock['Stock']}

        Lowest stock product:
        {lowest_stock.get('Name', 'Unknown')}
        Stock: {lowest_stock['Stock']}

        Highest stock value product:
        {highest_value.get('Name', 'Unknown')}
        Stock value: {highest_value['Stock Value']}

        Total inventory value:
        {valid_inventory['Stock Value'].sum()}
        """


    st.subheader("Inventory Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Products", len(df))
    col2.metric("Total Stock", int(df["Stock"].sum()))
    col3.metric(
        "Inventory Value",
        f"{df['Stock Value'].sum():,.2f}"
    )

    if "Category" in df.columns:
        st.subheader("Products by Category")
        st.bar_chart(df["Category"].value_counts())

    if "Brand" in df.columns:
        st.subheader("Products by Brand")
        st.bar_chart(df["Brand"].value_counts())

    if "Name" in df.columns:
        st.subheader("Stock Value by Product")
        st.bar_chart(
            df.groupby("Name")["Stock Value"].sum()
        )

        data_context += f"""

        Total Stock: {df['Stock'].sum()}
        Total Inventory Value: {df['Stock Value'].sum()}


        """

    st.divider()
    st.subheader("📊 Inventory Business Report")
    inventory_report = generate_inventory_report(df)
    recommendations = generate_business_recommendations(df)
    inventory_report += "\n\n" + recommendations
    data_context += "\n\nVERIFIED INVENTORY BUSINESS REPORT:\n" + inventory_report
    st.text(inventory_report)
    st.download_button(
        label="Download Inventory Report",
        data=inventory_report,
        file_name="inventory_business_report.txt",
        mime="text/plain"
    )

    excel_report = generate_excel_report(df)
    excel_buffer = __import__("io").BytesIO()
    excel_report.save(excel_buffer)
    excel_buffer.seek(0)

    st.download_button(
        label="Download Professional Excel Report",
        data=excel_buffer,
        file_name="inventory_business_report.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    st.divider()
    st.subheader("🔮 Inventory Demand Forecast")

    sales_df = pd.read_csv("data/sales.csv")
    sales_df.columns = sales_df.columns.str.strip()

    forecast_df = generate_inventory_forecast(
        sales_df,
        df
    )

    if not forecast_df.empty:
        st.write("Estimated demand and smart reordering recommendations:")

        st.dataframe(
            forecast_df,
            use_container_width=True
        )

        st.download_button(
            label="Download Inventory Forecast",
            data=forecast_df.to_csv(index=False),
            file_name="inventory_forecast.csv",
            mime="text/csv"
        )
    else:
        st.info("No matching products found between sales and inventory data.")

else:
    st.warning(
        "This CSV does not contain the required "
        "columns for sales or inventory analysis."
    )

# AI Chat Section
st.divider()

st.header("🤖 Ask Your AI Data Analyst")

st.write(
    "Ask questions about your uploaded dataset. "
    "Qwen will analyse the available data and explain the results."
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Ask a question about your data...")

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Qwen is analysing your data..."):

            q = question.lower()

            if "Stock" in df.columns:
                inventory = df.copy()
                inventory["Stock"] = pd.to_numeric(
                    inventory["Stock"], errors="coerce"
                )
                inventory = inventory.dropna(subset=["Stock"])

                if not inventory.empty and (
                    "lowest stock" in q or "least stock" in q
                ):
                    product = inventory.loc[
                        inventory["Stock"].idxmin()
                    ]
                    answer = (
                        f"The product with the lowest stock is "
                        f"{product.get('Name', 'Unknown')}, "
                        f"with {product['Stock']:,.0f} units."
                    )

                elif not inventory.empty and (
                    "highest stock" in q or "most stock" in q
                ):
                    product = inventory.loc[
                        inventory["Stock"].idxmax()
                    ]
                    answer = (
                        f"The product with the highest stock is "
                        f"{product.get('Name', 'Unknown')}, "
                        f"with {product['Stock']:,.0f} units."
                    )

                else:
                    answer = ask_ollama(question, data_context)

            else:
                answer = ask_ollama(question, data_context)

            st.markdown(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
