# Name: Abhishek Singh
# Roll Number: RU-25-10061
# Unit: Unit 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

from pathlib import Path
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
CLEANED_CSV_PATH = BASE_DIR / "cleaned_sales_transactions.csv"


def build_raw_sales_dataframe() -> pd.DataFrame:
    """Create raw DataFrame of 18 rows (16 unique + 2 duplicates) with intentional NaN values."""
    raw_data = [
        {"Order_ID": "ORD1001", "Date": "2026-11-02", "Region": "North", "Category": "Electronics", "Product": "Laptop Pro", "Units_Sold": 4, "Unit_Price": 68000.0},
        {"Order_ID": "ORD1002", "Date": "2026-11-03", "Region": "West", "Category": "Furniture", "Product": "Ergonomic Chair", "Units_Sold": 8, "Unit_Price": 9500.0},
        {"Order_ID": "ORD1003", "Date": "2026-11-05", "Region": "South", "Category": "Electronics", "Product": "4K Monitor", "Units_Sold": np.nan, "Unit_Price": 24500.0},
        {"Order_ID": "ORD1004", "Date": "2026-11-06", "Region": "East", "Category": "Stationery", "Product": "Whiteboard Kit", "Units_Sold": 15, "Unit_Price": 1800.0},
        {"Order_ID": "ORD1005", "Date": "2026-11-08", "Region": np.nan, "Category": "Electronics", "Product": "Wireless Keyboard", "Units_Sold": 20, "Unit_Price": 2200.0},
        {"Order_ID": "ORD1006", "Date": "2026-11-10", "Region": "North", "Category": "Furniture", "Product": "Standing Desk", "Units_Sold": 5, "Unit_Price": np.nan},
        {"Order_ID": "ORD1007", "Date": "2026-11-11", "Region": "West", "Category": "Electronics", "Product": "USB-C Dock", "Units_Sold": 12, "Unit_Price": 6400.0},
        {"Order_ID": "ORD1008", "Date": "2026-11-13", "Region": "South", "Category": "Stationery", "Product": "Laser Paper Pack", "Units_Sold": 30, "Unit_Price": 450.0},
        {"Order_ID": "ORD1009", "Date": "2026-11-15", "Region": "North", "Category": np.nan, "Product": "Noise-Cancel Headset", "Units_Sold": 10, "Unit_Price": 8900.0},
        {"Order_ID": "ORD1010", "Date": "2026-11-16", "Region": "East", "Category": "Furniture", "Product": "Conference Table", "Units_Sold": 2, "Unit_Price": 42000.0},
        {"Order_ID": "ORD1011", "Date": "2026-11-18", "Region": "West", "Category": "Stationery", "Product": "Planner Bundle", "Units_Sold": np.nan, "Unit_Price": 750.0},
        {"Order_ID": "ORD1012", "Date": "2026-11-20", "Region": "South", "Category": "Electronics", "Product": "Projector HD", "Units_Sold": 3, "Unit_Price": 38000.0},
        {"Order_ID": "ORD1013", "Date": "2026-11-22", "Region": "North", "Category": "Stationery", "Product": "Marker Set", "Units_Sold": 25, "Unit_Price": np.nan},
        {"Order_ID": "ORD1014", "Date": "2026-11-24", "Region": "East", "Category": "Electronics", "Product": "Router Mesh", "Units_Sold": 7, "Unit_Price": 11500.0},
        {"Order_ID": "ORD1015", "Date": "2026-11-26", "Region": "West", "Category": "Furniture", "Product": "Bookshelf Rack", "Units_Sold": 6, "Unit_Price": 12800.0},
        {"Order_ID": "ORD1016", "Date": "2026-11-28", "Region": "North", "Category": "Electronics", "Product": "Tablet Air", "Units_Sold": 9, "Unit_Price": 32000.0},
        # 2 intentional duplicate rows
        {"Order_ID": "ORD1002", "Date": "2026-11-03", "Region": "West", "Category": "Furniture", "Product": "Ergonomic Chair", "Units_Sold": 8, "Unit_Price": 9500.0},
        {"Order_ID": "ORD1007", "Date": "2026-11-11", "Region": "West", "Category": "Electronics", "Product": "USB-C Dock", "Units_Sold": 12, "Unit_Price": 6400.0},
    ]
    return pd.DataFrame(raw_data)


def clean_and_enrich_sales(df_raw: pd.DataFrame) -> pd.DataFrame:
    """Remove duplicates, impute missing values with median/mode, and compute aligned Total_Sales."""
    print(f"Raw Shape (with duplicates & NaNs): {df_raw.shape}")
    print("Missing Values Before Cleaning:\n" + df_raw.isna().sum().to_string())

    # 1. Remove duplicate rows
    df = df_raw.drop_duplicates().reset_index(drop=True)

    # 2. Impute numeric columns with median and categorical columns with mode
    units_median = df["Units_Sold"].median()
    price_median = df["Unit_Price"].median()
    region_mode = df["Region"].mode()[0]
    category_mode = df["Category"].mode()[0]

    df["Units_Sold"] = df["Units_Sold"].fillna(units_median)
    df["Unit_Price"] = df["Unit_Price"].fillna(price_median)
    df["Region"] = df["Region"].fillna(region_mode)
    df["Category"] = df["Category"].fillna(category_mode)

    # 3. Compute Total_Sales via Series arithmetic & explicit index alignment
    units_series = df.set_index("Order_ID")["Units_Sold"]
    # Reverse index order on price_series to verify Pandas automatic index data alignment
    price_series = df.set_index("Order_ID")["Unit_Price"].iloc[::-1]
    aligned_total_sales = units_series * price_series

    df["Total_Sales"] = df["Order_ID"].map(aligned_total_sales)
    return df


def main() -> None:
    pd.set_option("display.width", 120)
    pd.set_option("display.max_columns", 10)

    print("=" * 84)
    print("         END-TO-END SALES DATA CLEANING & AGGREGATION (Q5.1)")
    print("=" * 84)

    df_raw = build_raw_sales_dataframe()
    df_clean = clean_and_enrich_sales(df_raw)
    df_clean.to_csv(CLEANED_CSV_PATH, index=False)

    print(f"\nCleaned Shape (after deduplication & imputation): {df_clean.shape}")
    print("Missing Values After Cleaning:", int(df_clean.isna().sum().sum()))

    # 4. Filtering using .loc (label/boolean condition) and .iloc (positional slicing)
    high_value_loc = df_clean.loc[
        (df_clean["Total_Sales"] >= 80000) & (df_clean["Category"] == "Electronics"),
        ["Order_ID", "Region", "Product", "Units_Sold", "Unit_Price", "Total_Sales"],
    ]
    print("\n--- Filtered via .loc (Electronics orders with Total_Sales >= 80,000) ---")
    print(high_value_loc.to_string(index=False))

    first_five_iloc = df_clean.iloc[0:5, [0, 1, 2, 4, 7]]
    print("\n--- Sliced via .iloc (First 5 rows, selected positional columns) ---")
    print(first_five_iloc.to_string(index=False))

    # 5. Grouped summaries (groupby + agg: sum, mean, count) by Region and Category
    grouped_summary = (
        df_clean.groupby(["Region", "Category"])["Total_Sales"]
        .agg(Total_Revenue="sum", Mean_Order_Value="mean", Order_Count="count")
        .round(2)
    )
    print("\n--- Grouped Summary by Region & Category (sum, mean, count) ---")
    print(grouped_summary.to_string())

    # 6. Statistical summary via describe()
    print("\n--- Descriptive Statistics (describe()) ---")
    print(df_clean[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2).to_string())
    print(f"\nSaved cleaned dataset to: {CLEANED_CSV_PATH.name}")
    print("=" * 84)


if __name__ == "__main__":
    main()
