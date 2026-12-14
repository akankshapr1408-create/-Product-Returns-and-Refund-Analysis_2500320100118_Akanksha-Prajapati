from pathlib import Path
import pandas as pd
import streamlit as st


st.set_page_config(page_title="Product Returns & Refund Analysis", layout="wide")


@st.cache_data
def load_data():
    base_dir = Path(__file__).resolve().parent.parent
    clean_dir = base_dir / "data" / "clean"
    orders = pd.read_csv(clean_dir / "fact_orders.csv")
    returns = pd.read_csv(clean_dir / "fact_returns.csv")
    products = pd.read_csv(clean_dir / "dim_products.csv")
    reasons = pd.read_csv(clean_dir / "dim_reason.csv")
    dates = pd.read_csv(clean_dir / "dim_date.csv")
    return orders, returns, products, reasons, dates


orders_df, returns_df, products_df, reasons_df, dates_df = load_data()

orders_view = (
    orders_df.merge(products_df[["product_id", "product_name", "category"]], on="product_id", how="left")
    .merge(dates_df[["date_key", "year", "month", "month_name"]], on="date_key", how="left")
)
orders_view["year_month"] = orders_view["year"].astype(str) + "-" + orders_view["month"].astype(str).str.zfill(2)

returns_view = (
    returns_df.merge(products_df[["product_id", "product_name", "category"]], on="product_id", how="left")
    .merge(reasons_df[["reason_id", "return_reason", "reason_group"]], on="reason_id", how="left")
    .merge(orders_df[["order_id", "region", "discount_pct"]], on="order_id", how="left")
    .merge(dates_df[["date_key", "year", "month", "month_name"]], on="date_key", how="left")
)
returns_view["year_month"] = returns_view["year"].astype(str) + "-" + returns_view["month"].astype(str).str.zfill(2)

st.title("Product Returns and Refund Analysis")
st.caption("Data source: Cleaned star-schema tables in data/clean/ (fact_orders.csv, fact_returns.csv, dim_products.csv, dim_reason.csv, dim_date.csv)")

st.sidebar.header("Filter Data")
all_regions = sorted(orders_view["region"].dropna().unique().tolist())
all_categories = sorted(orders_view["category"].dropna().unique().tolist())
all_months = sorted(orders_view["year_month"].dropna().unique().tolist())
all_reasons = sorted(returns_view["return_reason"].dropna().unique().tolist())

selected_regions = st.sidebar.multiselect("Region", all_regions, default=all_regions)
selected_categories = st.sidebar.multiselect("Category", all_categories, default=all_categories)
selected_months = st.sidebar.multiselect("Order / Return Month", all_months, default=all_months)
selected_reasons = st.sidebar.multiselect("Return Reason", all_reasons, default=all_reasons)

filtered_orders = orders_view[
    orders_view["region"].isin(selected_regions)
    & orders_view["category"].isin(selected_categories)
    & orders_view["year_month"].isin(selected_months)
].copy()

filtered_returns = returns_view[
    returns_view["region"].isin(selected_regions)
    & returns_view["category"].isin(selected_categories)
    & returns_view["year_month"].isin(selected_months)
    & returns_view["return_reason"].isin(selected_reasons)
].copy()

total_orders = len(filtered_orders)
returned_order_ids = set(filtered_returns["order_id"].unique())
matched_returned_orders = filtered_orders["order_id"].isin(returned_order_ids).sum()
order_return_rate = (matched_returned_orders * 100.0 / total_orders) if total_orders > 0 else 0.0
net_sales = filtered_orders["net_amount"].sum()
total_refund = filtered_returns["refund_amount"].sum()
refund_rate = (total_refund * 100.0 / net_sales) if net_sales > 0 else 0.0

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Orders", f"{total_orders:,}")
c2.metric("Order Return Rate", f"{order_return_rate:.2f}%")
c3.metric("Total Refund Amount", f"INR {total_refund:,.2f}")
c4.metric("Refund Rate (% of Net Sales)", f"{refund_rate:.2f}%")

st.divider()

col_left, col_right = st.columns(2)

with col_left:
    st.subheader("Monthly Refund Trend")
    monthly_chart = (
        filtered_returns.groupby("year_month", as_index=False)["refund_amount"]
        .sum()
        .sort_values("year_month")
        .set_index("year_month")
    )
    if not monthly_chart.empty:
        st.line_chart(monthly_chart)
    else:
        st.info("No return rows match the current filter selection.")

with col_right:
    st.subheader("Refund Loss by Category")
    cat_chart = (
        filtered_returns.groupby("category", as_index=False)["refund_amount"]
        .sum()
        .sort_values("refund_amount", ascending=False)
        .set_index("category")
    )
    if not cat_chart.empty:
        st.bar_chart(cat_chart)
    else:
        st.info("No category data available for the current filters.")

st.subheader("Top Return Reasons by Refund Amount")
reason_chart = (
    filtered_returns.groupby("return_reason", as_index=False)["refund_amount"]
    .sum()
    .sort_values("refund_amount", ascending=False)
    .set_index("return_reason")
)
if not reason_chart.empty:
    st.bar_chart(reason_chart)
else:
    st.info("No return reason data available for the current filters.")

with st.expander("View Filtered Return Records"):
    st.dataframe(
        filtered_returns[
            [
                "return_id",
                "order_id",
                "return_date",
                "region",
                "category",
                "product_name",
                "return_reason",
                "return_qty",
                "refund_amount",
                "return_type",
                "days_to_return",
            ]
        ].sort_values("return_date", ascending=False),
        use_container_width=True,
    )
