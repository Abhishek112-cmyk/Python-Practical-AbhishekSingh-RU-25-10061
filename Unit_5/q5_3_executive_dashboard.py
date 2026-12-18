# Name: Abhishek Singh
# Roll Number: RU-25-10061
# Unit: Unit 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question: 5.3 - Executive Business Analytics Dashboard

from pathlib import Path
import matplotlib
matplotlib.use("Agg")  # Headless backend for reliable high-DPI image export
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
METRICS_CSV_PATH = BASE_DIR / "executive_monthly_metrics.csv"
DASHBOARD_PNG_PATH = BASE_DIR / "dashboard.png"


def generate_business_datasets() -> tuple[pd.DataFrame, pd.Series, np.ndarray]:
    """Create 12-month financial dataset, product category totals, and order-value sample."""
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    revenue = [420, 445, 480, 510, 535, 560, 548, 590, 625, 670, 720, 785]     # in INR Thousands
    expenses = [310, 320, 335, 350, 362, 375, 370, 390, 405, 425, 450, 478]    # in INR Thousands
    ad_spend = [38, 42, 46, 50, 53, 57, 54, 61, 66, 72, 79, 86]                # in INR Thousands

    monthly_df = pd.DataFrame({
        "Month": months,
        "Revenue_K": revenue,
        "Expenses_K": expenses,
        "Ad_Spend_K": ad_spend,
    })
    monthly_df["Profit_K"] = monthly_df["Revenue_K"] - monthly_df["Expenses_K"]

    category_totals = pd.Series(
        {
            "Cloud & SaaS": 2450,
            "Enterprise Hardware": 1890,
            "AI Analytics": 1520,
            "Cybersecurity": 1140,
            "Consulting": 888,
        },
        name="Annual_Sales_K",
    )

    rng = np.random.default_rng(seed=2026)
    order_values = np.clip(rng.normal(loc=18.5, scale=5.2, size=180), 4.0, 36.0)  # in INR Thousands
    return monthly_df, category_totals, order_values


def build_executive_dashboard(
    monthly_df: pd.DataFrame,
    category_totals: pd.Series,
    order_values: np.ndarray,
    output_path: Path,
) -> None:
    """Create and save a styled 2x2 Matplotlib dashboard using the OO fig, axes = plt.subplots() API."""
    plt.rcParams.update({
        "font.sans-serif": "DejaVu Sans",
        "axes.edgecolor": "#CBD5E1",
        "axes.linewidth": 0.9,
    })

    fig, axes = plt.subplots(2, 2, figsize=(14, 9.5), dpi=300)
    fig.patch.set_facecolor("#F8FAFC")
    k_fmt = FuncFormatter(lambda val, _: f"₹{val:,.0f}K")

    for ax in axes.flat:
        ax.set_facecolor("#FFFFFF")
        ax.grid(True, linestyle="--", linewidth=0.6, alpha=0.55, color="#94A3B8")
        ax.set_axisbelow(True)

    # (1) Top-Left: Line Plot - Monthly Revenue vs. Expenses
    ax1 = axes[0, 0]
    ax1.plot(
        monthly_df["Month"], monthly_df["Revenue_K"],
        marker="o", linewidth=2.4, color="#1D4ED8", label="Monthly Revenue",
    )
    ax1.plot(
        monthly_df["Month"], monthly_df["Expenses_K"],
        marker="s", linewidth=2.2, linestyle="--", color="#DC2626", label="Operating Expenses",
    )
    ax1.fill_between(
        monthly_df["Month"], monthly_df["Expenses_K"], monthly_df["Revenue_K"],
        color="#93C5FD", alpha=0.25, label="Net Profit Margin Band",
    )
    ax1.set_title("1. Monthly Revenue vs. Operating Expenses", fontsize=12, fontweight="bold", color="#0F172A", pad=10)
    ax1.set_xlabel("Month (FY 2026)", fontsize=10, color="#334155")
    ax1.set_ylabel("Amount (INR Thousands)", fontsize=10, color="#334155")
    ax1.yaxis.set_major_formatter(k_fmt)
    ax1.legend(loc="upper left", frameon=True, facecolor="#F8FAFC", fontsize=9)

    # (2) Top-Right: Scatter Plot - Advertising Spend vs. Profit
    ax2 = axes[0, 1]
    sc = ax2.scatter(
        monthly_df["Ad_Spend_K"], monthly_df["Profit_K"],
        c=monthly_df["Revenue_K"], cmap="viridis", s=95, edgecolors="#0F172A",
        linewidth=0.8, alpha=0.92, label="Monthly Observation",
    )
    slope, intercept = np.polyfit(monthly_df["Ad_Spend_K"], monthly_df["Profit_K"], 1)
    x_line = np.linspace(monthly_df["Ad_Spend_K"].min(), monthly_df["Ad_Spend_K"].max(), 50)
    ax2.plot(
        x_line, slope * x_line + intercept,
        color="#EA580C", linestyle="-.", linewidth=2.0,
        label=f"Linear Fit (Slope = {slope:.2f}x)",
    )
    cbar = fig.colorbar(sc, ax=ax2, pad=0.02)
    cbar.set_label("Revenue (₹K)", fontsize=9)
    ax2.set_title("2. Advertising Spend vs. Monthly Profit", fontsize=12, fontweight="bold", color="#0F172A", pad=10)
    ax2.set_xlabel("Advertising Spend (₹K)", fontsize=10, color="#334155")
    ax2.set_ylabel("Net Profit (₹K)", fontsize=10, color="#334155")
    ax2.xaxis.set_major_formatter(k_fmt)
    ax2.yaxis.set_major_formatter(k_fmt)
    ax2.legend(loc="upper left", frameon=True, facecolor="#F8FAFC", fontsize=9)

    # (3) Bottom-Left: Bar Chart - Category-Wise Sales Totals
    ax3 = axes[1, 0]
    palette = ["#1E40AF", "#2563EB", "#0284C7", "#0D9488", "#6366F1"]
    bars = ax3.bar(
        category_totals.index, category_totals.values,
        color=palette, edgecolor="#0F172A", linewidth=0.7, width=0.58, label="FY26 Category Revenue",
    )
    for bar in bars:
        height = bar.get_height()
        ax3.annotate(
            f"₹{height:,.0f}K",
            xy=(bar.get_x() + bar.get_width() / 2, height),
            xytext=(0, 5), textcoords="offset points",
            ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#1E293B",
        )
    ax3.set_title("3. Annual Category-Wise Sales Performance", fontsize=12, fontweight="bold", color="#0F172A", pad=10)
    ax3.set_xlabel("Product Category", fontsize=10, color="#334155")
    ax3.set_ylabel("Total Sales (₹K)", fontsize=10, color="#334155")
    ax3.set_ylim(0, category_totals.max() * 1.16)
    ax3.yaxis.set_major_formatter(k_fmt)
    ax3.tick_params(axis="x", rotation=15)
    ax3.legend(loc="upper right", frameon=True, facecolor="#F8FAFC", fontsize=9)

    # (4) Bottom-Right: Histogram - Order-Value Distribution
    ax4 = axes[1, 1]
    ax4.hist(
        order_values, bins=14, color="#3B82F6", edgecolor="#1E3A8A",
        alpha=0.82, label="Order Values (n=180)",
    )
    mean_val = float(np.mean(order_values))
    median_val = float(np.median(order_values))
    ax4.axvline(mean_val, color="#DC2626", linestyle="--", linewidth=2.0, label=f"Mean: ₹{mean_val:.1f}K")
    ax4.axvline(median_val, color="#16A34A", linestyle=":", linewidth=2.2, label=f"Median: ₹{median_val:.1f}K")
    ax4.set_title("4. Customer Order-Value Distribution", fontsize=12, fontweight="bold", color="#0F172A", pad=10)
    ax4.set_xlabel("Order Value (₹K)", fontsize=10, color="#334155")
    ax4.set_ylabel("Frequency (Orders)", fontsize=10, color="#334155")
    ax4.xaxis.set_major_formatter(k_fmt)
    ax4.legend(loc="upper right", frameon=True, facecolor="#F8FAFC", fontsize=9)

    fig.suptitle(
        "Executive Business Analytics Dashboard — FY 2026 Performance Overview\n"
        "Prepared by: Abhishek Singh (RU-25-10061)",
        fontsize=15, fontweight="bold", color="#0F172A", y=0.98,
    )
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    fig.savefig(output_path, dpi=300, facecolor=fig.get_facecolor())
    plt.close(fig)


def main() -> None:
    monthly_df, category_totals, order_values = generate_business_datasets()
    monthly_df.to_csv(METRICS_CSV_PATH, index=False)
    build_executive_dashboard(monthly_df, category_totals, order_values, DASHBOARD_PNG_PATH)

    print("=" * 68)
    print("       EXECUTIVE BUSINESS ANALYTICS DASHBOARD (Q5.3)")
    print("=" * 68)
    print(f"Annual Revenue : INR {monthly_df['Revenue_K'].sum():,}K")
    print(f"Annual Expenses: INR {monthly_df['Expenses_K'].sum():,}K")
    print(f"Annual Profit  : INR {monthly_df['Profit_K'].sum():,}K")
    print(f"Saved Metrics  : {METRICS_CSV_PATH.name}")
    print(f"Saved Chart    : {DASHBOARD_PNG_PATH.name} (300 DPI)")
    print("=" * 68)


if __name__ == "__main__":
    main()
