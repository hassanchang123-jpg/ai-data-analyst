import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter


def generate_excel_report(df):

    wb = Workbook()

    # Sheet 1: Inventory Summary
    ws = wb.active
    ws.title = "Inventory Summary"

    ws.append(["AI INVENTORY BUSINESS REPORT"])
    ws.append([])
    ws.append(["Metric", "Value"])

    ws.append(["Total Products", len(df)])
    ws.append(["Total Stock Units", int(df["Stock"].sum())])
    ws.append(["Total Inventory Value", float(df["Stock Value"].sum())])

    for status in ["Critical", "Low Stock", "Out of Stock", "Healthy"]:
        count = (df["Stock Status"] == status).sum()
        ws.append([status + " Products", int(count)])

    # Sheet 2: Stock Details
    details = wb.create_sheet("Stock Details")

    details.append(df.columns.tolist())

    for row in df.itertuples(index=False, name=None):
        details.append(list(row))

    # Sheet 3: Restocking Plan
    restock = df[
        df["Stock Status"].isin(["Critical", "Low Stock"])
    ].copy()

    restock["Recommended Order"] = (
        50 - restock["Stock"]
    ).clip(lower=0)

    plan = wb.create_sheet("Restocking Plan")

    plan.append(["Product Name", "Current Stock", "Stock Status", "Recommended Order"])

    for _, product in restock.iterrows():
        plan.append([
            product["Name"],
            int(product["Stock"]),
            product["Stock Status"],
            int(product["Recommended Order"])
        ])

    # Professional formatting
    for sheet in wb.worksheets:

        sheet.freeze_panes = "A2"

        for cell in sheet[1]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill(
                start_color="1F4E78",
                end_color="1F4E78",
                fill_type="solid"
            )
            cell.alignment = Alignment(horizontal="center")

        for column in sheet.columns:
            max_length = 0
            column_letter = get_column_letter(column[0].column)

            for cell in column:
                if cell.value is not None:
                    max_length = max(
                        max_length,
                        len(str(cell.value))
                    )

            sheet.column_dimensions[column_letter].width = min(
                max_length + 3, 45
            )

    return wb
