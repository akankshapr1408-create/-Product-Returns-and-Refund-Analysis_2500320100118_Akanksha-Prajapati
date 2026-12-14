import json
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd


def main():
    base_dir = Path(__file__).resolve().parent.parent
    clean_dir = base_dir / "data" / "clean"
    reports_dir = base_dir / "reports"
    charts_dir = reports_dir / "charts"
    charts_dir.mkdir(parents=True, exist_ok=True)

    df_orders = pd.read_csv(clean_dir / "fact_orders.csv")
    df_returns = pd.read_csv(clean_dir / "fact_returns.csv")
    df_orphans = pd.read_csv(clean_dir / "orphan_returns.csv")
    df_prod = pd.read_csv(clean_dir / "dim_products.csv")
    df_date = pd.read_csv(clean_dir / "dim_date.csv")
    df_reason = pd.read_csv(clean_dir / "dim_reason.csv")

    order_ret_agg = (
        df_returns.groupby("order_id", as_index=False)
        .agg(
            return_events=("return_id", "count"),
            returned_units=("return_qty", "sum"),
            refund_amount=("refund_amount", "sum"),
            avg_days_to_return=("days_to_return", "mean"),
        )
    )

    orders_enriched = (
        df_orders.merge(df_date[["date_key", "year", "month", "month_name"]], on="date_key", how="left")
        .merge(df_prod[["product_id", "product_name", "category"]], on="product_id", how="left")
        .merge(order_ret_agg, on="order_id", how="left")
    )
    orders_enriched["return_events"] = orders_enriched["return_events"].fillna(0).astype(int)
    orders_enriched["returned_units"] = orders_enriched["returned_units"].fillna(0).astype(int)
    orders_enriched["refund_amount"] = orders_enriched["refund_amount"].fillna(0.0)
    orders_enriched["is_returned"] = (orders_enriched["return_events"] > 0).astype(int)

    total_orders = int(len(df_orders))
    returned_orders = int(orders_enriched["is_returned"].sum())
    units_sold = int(df_orders["quantity"].sum())
    returned_units = int(df_returns["return_qty"].sum())
    total_return_events = int(len(df_returns))
    gross_sales = round(float(df_orders["gross_amount"].sum()), 2)
    net_sales = round(float(df_orders["net_amount"].sum()), 2)
    total_refund = round(float(df_returns["refund_amount"].sum()), 2)
    net_revenue_after_refunds = round(net_sales - total_refund, 2)
    order_return_rate_pct = round(returned_orders * 100.0 / total_orders, 2)
    unit_return_rate_pct = round(returned_units * 100.0 / units_sold, 2)
    refund_rate_pct = round(total_refund * 100.0 / net_sales, 2)
    avg_days_to_return = round(float(df_returns["days_to_return"].mean()), 2)
    partial_return_count = int((df_returns["return_type"] == "Partial").sum())
    full_return_count = int((df_returns["return_type"] == "Full").sum())
    repeated_return_orders = int((order_ret_agg["return_events"] > 1).sum())
    orphan_return_count = int(len(df_orphans))

    monthly = (
        orders_enriched.groupby(["year", "month", "month_name"], as_index=False)
        .agg(
            total_orders=("order_id", "count"),
            returned_orders=("is_returned", "sum"),
            net_sales=("net_amount", "sum"),
            total_refund=("refund_amount", "sum"),
        )
        .sort_values(["year", "month"])
    )
    monthly["order_return_rate_pct"] = (monthly["returned_orders"] * 100.0 / monthly["total_orders"]).round(2)
    monthly["refund_rate_pct"] = (monthly["total_refund"] * 100.0 / monthly["net_sales"]).round(2)

    by_region = (
        orders_enriched.groupby("region", as_index=False)
        .agg(
            total_orders=("order_id", "count"),
            returned_orders=("is_returned", "sum"),
            units_sold=("quantity", "sum"),
            returned_units=("returned_units", "sum"),
            net_sales=("net_amount", "sum"),
            total_refund=("refund_amount", "sum"),
        )
        .sort_values("total_refund", ascending=False)
    )
    by_region["order_return_rate_pct"] = (by_region["returned_orders"] * 100.0 / by_region["total_orders"]).round(2)
    by_region["refund_rate_pct"] = (by_region["total_refund"] * 100.0 / by_region["net_sales"]).round(2)

    by_category = (
        orders_enriched.groupby("category", as_index=False)
        .agg(
            total_orders=("order_id", "count"),
            returned_orders=("is_returned", "sum"),
            units_sold=("quantity", "sum"),
            returned_units=("returned_units", "sum"),
            net_sales=("net_amount", "sum"),
            total_refund=("refund_amount", "sum"),
        )
        .sort_values("returned_units", ascending=False)
    )
    by_category["unit_return_rate_pct"] = (by_category["returned_units"] * 100.0 / by_category["units_sold"]).round(2)
    by_category["order_return_rate_pct"] = (by_category["returned_orders"] * 100.0 / by_category["total_orders"]).round(2)
    by_category["refund_rate_pct"] = (by_category["total_refund"] * 100.0 / by_category["net_sales"]).round(2)
    by_category = by_category.sort_values("unit_return_rate_pct", ascending=False)

    by_product = (
        orders_enriched.groupby(["product_id", "product_name", "category"], as_index=False)
        .agg(
            total_orders=("order_id", "count"),
            returned_orders=("is_returned", "sum"),
            units_sold=("quantity", "sum"),
            returned_units=("returned_units", "sum"),
            net_sales=("net_amount", "sum"),
            total_refund=("refund_amount", "sum"),
        )
    )
    by_product["unit_return_rate_pct"] = (by_product["returned_units"] * 100.0 / by_product["units_sold"]).round(2)
    by_product["refund_rate_pct"] = (by_product["total_refund"] * 100.0 / by_product["net_sales"]).round(2)
    by_product = by_product.sort_values(["unit_return_rate_pct", "total_refund"], ascending=[False, False])

    by_reason = (
        df_returns.merge(df_reason, on="reason_id", how="left")
        .groupby(["return_reason", "reason_group"], as_index=False)
        .agg(
            return_count=("return_id", "count"),
            returned_units=("return_qty", "sum"),
            total_refund=("refund_amount", "sum"),
        )
        .sort_values(["return_count", "total_refund"], ascending=[False, False])
    )
    by_reason["refund_share_pct"] = (by_reason["total_refund"] * 100.0 / total_refund).round(2)

    orders_enriched["discount_band"] = orders_enriched["discount_pct"].apply(
        lambda d: "No Discount (0%)" if d == 0 else ("Low Discount (1%-10%)" if d <= 0.10 else "High Discount (15%+)")
    )
    by_discount = (
        orders_enriched.groupby("discount_band", as_index=False)
        .agg(
            total_orders=("order_id", "count"),
            returned_orders=("is_returned", "sum"),
            net_sales=("net_amount", "sum"),
            total_refund=("refund_amount", "sum"),
        )
    )
    by_discount["order_return_rate_pct"] = (by_discount["returned_orders"] * 100.0 / by_discount["total_orders"]).round(2)
    by_discount["refund_rate_pct"] = (by_discount["total_refund"] * 100.0 / by_discount["net_sales"]).round(2)

    sample_five = by_product.head(5)[
        ["product_id", "product_name", "category", "units_sold", "returned_units", "unit_return_rate_pct", "total_refund"]
    ].copy()
    sample_five["total_refund"] = sample_five["total_refund"].round(2)
    sample_five.to_csv(reports_dir / "five_product_verification.csv", index=False)

    kpis = {
        "summary": {
            "total_orders": total_orders,
            "returned_orders": returned_orders,
            "total_return_events": total_return_events,
            "units_sold": units_sold,
            "returned_units": returned_units,
            "order_return_rate_pct": order_return_rate_pct,
            "unit_return_rate_pct": unit_return_rate_pct,
            "gross_sales_amount": gross_sales,
            "net_sales_amount": net_sales,
            "total_refund_amount": total_refund,
            "net_revenue_after_refunds": net_revenue_after_refunds,
            "refund_rate_pct": refund_rate_pct,
            "avg_days_to_return": avg_days_to_return,
            "full_return_events": full_return_count,
            "partial_return_events": partial_return_count,
            "repeated_return_orders": repeated_return_orders,
            "orphan_return_rows": orphan_return_count,
        },
        "monthly_trend": monthly.round(2).to_dict(orient="records"),
        "by_region": by_region.round(2).to_dict(orient="records"),
        "by_category": by_category.round(2).to_dict(orient="records"),
        "top_5_reasons": by_reason.head(5).round(2).to_dict(orient="records"),
        "top_5_high_return_products": sample_five.to_dict(orient="records"),
        "by_discount_band": by_discount.round(2).to_dict(orient="records"),
    }

    with open(reports_dir / "kpis.json", "w", encoding="utf-8") as f:
        json.dump(kpis, f, indent=2)

    plt.rcParams.update({"axes.edgecolor": "#cbd5e1", "axes.linewidth": 0.8})

    fig, ax1 = plt.subplots(figsize=(10, 5.2))
    x = range(len(monthly))
    bars = ax1.bar(x, monthly["total_refund"], color="#93c5fd", label="Total Refund Amount (INR)")
    ax1.set_title("Monthly Refund Amount and Order Return Rate (2024)", fontsize=13, fontweight="bold", pad=12)
    ax1.set_xlabel("Month", fontsize=11)
    ax1.set_ylabel("Total Refund Amount (INR)", fontsize=11, color="#1d4ed8")
    ax1.set_xticks(list(x))
    ax1.set_xticklabels(monthly["month_name"])
    ax1.grid(axis="y", linestyle="--", alpha=0.4)

    ax2 = ax1.twinx()
    ax2.plot(
        list(x),
        monthly["order_return_rate_pct"],
        color="#dc2626",
        marker="o",
        linewidth=2.2,
        label="Order Return Rate (%)",
    )
    ax2.set_ylabel("Order Return Rate (%)", fontsize=11, color="#dc2626")
    ax2.set_ylim(0, max(monthly["order_return_rate_pct"].max() * 1.25, 10))
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper left", frameon=True)
    fig.tight_layout()
    fig.savefig(charts_dir / "monthly_trend.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8.5, 5))
    reg_bars = ax.bar(by_region["region"], by_region["total_refund"], color=["#1e3a8a", "#2563eb", "#3b82f6", "#60a5fa"])
    ax.set_title("Total Refund Loss and Return Rate by Region", fontsize=13, fontweight="bold", pad=12)
    ax.set_xlabel("Region", fontsize=11)
    ax.set_ylabel("Total Refund Amount (INR)", fontsize=11)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    for bar, rate in zip(reg_bars, by_region["order_return_rate_pct"]):
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2, h + (by_region["total_refund"].max() * 0.015), f"{h:,.0f}\n({rate:.1f}%)", ha="center", va="bottom", fontsize=9)
    ax.set_ylim(0, by_region["total_refund"].max() * 1.18)
    fig.tight_layout()
    fig.savefig(charts_dir / "by_region.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(9, 5))
    cat_sorted = by_category.sort_values("unit_return_rate_pct", ascending=True)
    cat_bars = ax.barh(cat_sorted["category"], cat_sorted["unit_return_rate_pct"], color="#0f766e")
    ax.set_title("Unit Return Rate (%) by Product Category", fontsize=13, fontweight="bold", pad=12)
    ax.set_xlabel("Unit Return Rate (%)", fontsize=11)
    ax.set_ylabel("Product Category", fontsize=11)
    ax.grid(axis="x", linestyle="--", alpha=0.4)
    for bar, refund in zip(cat_bars, cat_sorted["total_refund"]):
        w = bar.get_width()
        ax.text(w + 0.4, bar.get_y() + bar.get_height() / 2, f"{w:.1f}% (INR {refund:,.0f})", va="center", fontsize=9)
    ax.set_xlim(0, cat_sorted["unit_return_rate_pct"].max() * 1.32)
    fig.tight_layout()
    fig.savefig(charts_dir / "by_category.png", dpi=150)
    plt.close(fig)

    top5_reasons = by_reason.head(5).sort_values("total_refund", ascending=True)
    fig, ax = plt.subplots(figsize=(9.5, 5.2))
    reason_bars = ax.barh(top5_reasons["return_reason"], top5_reasons["total_refund"], color="#b91c1c")
    ax.set_title("Problem Area: Top 5 Return Reasons by Refund Loss", fontsize=13, fontweight="bold", pad=12)
    ax.set_xlabel("Total Refund Amount (INR)", fontsize=11)
    ax.set_ylabel("Return Reason", fontsize=11)
    ax.grid(axis="x", linestyle="--", alpha=0.4)
    for bar, cnt, share in zip(reason_bars, top5_reasons["return_count"], top5_reasons["refund_share_pct"]):
        w = bar.get_width()
        ax.text(w + (top5_reasons["total_refund"].max() * 0.015), bar.get_y() + bar.get_height() / 2, f"INR {w:,.0f} ({cnt} returns, {share:.1f}%)", va="center", fontsize=9)
    ax.set_xlim(0, top5_reasons["total_refund"].max() * 1.52)
    fig.tight_layout()
    fig.savefig(charts_dir / "problem_area.png", dpi=150)
    plt.close(fig)

    print(f"Saved KPIs to {reports_dir / 'kpis.json'} and 4 charts to {charts_dir}")


if __name__ == "__main__":
    main()
