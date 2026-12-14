from pathlib import Path
import sqlite3
import sys
import pandas as pd


def main():
    base_dir = Path(__file__).resolve().parent.parent
    clean_dir = base_dir / "data" / "clean"
    reports_dir = base_dir / "reports"
    db_path = base_dir / "data" / "returns_analysis.db"
    reports_dir.mkdir(parents=True, exist_ok=True)

    df_date = pd.read_csv(clean_dir / "dim_date.csv")
    df_cust = pd.read_csv(clean_dir / "dim_customers.csv")
    df_prod = pd.read_csv(clean_dir / "dim_products.csv")
    df_reason = pd.read_csv(clean_dir / "dim_reason.csv")
    df_orders = pd.read_csv(clean_dir / "fact_orders.csv")
    df_returns = pd.read_csv(clean_dir / "fact_returns.csv")
    df_orphans = pd.read_csv(clean_dir / "orphan_returns.csv")
    df_qlog = pd.read_csv(reports_dir / "data_quality_log.csv")

    results = []

    def record(test_id, test_name, passed, details):
        status = "PASS" if passed else "FAIL"
        results.append({
            "test_id": test_id,
            "test_name": test_name,
            "status": status,
            "details": details,
        })
        print(f"{status} | {test_id} | {test_name} -> {details}")

    dup_checks = {
        "dim_date.date_key": int(df_date["date_key"].duplicated().sum()),
        "dim_customers.customer_id": int(df_cust["customer_id"].duplicated().sum()),
        "dim_products.product_id": int(df_prod["product_id"].duplicated().sum()),
        "dim_reason.reason_id": int(df_reason["reason_id"].duplicated().sum()),
        "fact_orders.order_id": int(df_orders["order_id"].duplicated().sum()),
        "fact_returns.return_id": int(df_returns["return_id"].duplicated().sum()),
    }
    total_dups = sum(dup_checks.values())
    record(
        "T01",
        "No duplicate primary keys across dimension and fact tables",
        total_dups == 0,
        f"Duplicate count sum = {total_dups}",
    )

    required_orders = ["order_id", "date_key", "order_date", "customer_id", "product_id", "region", "quantity", "unit_price", "net_amount"]
    required_returns = ["return_id", "order_id", "date_key", "return_date", "customer_id", "product_id", "reason_id", "return_qty", "refund_amount"]
    nulls_orders = int(df_orders[required_orders].isna().sum().sum())
    nulls_returns = int(df_returns[required_returns].isna().sum().sum())
    record(
        "T02",
        "No missing required fields in fact_orders and fact_returns",
        (nulls_orders + nulls_returns) == 0,
        f"Missing cells: orders={nulls_orders}, returns={nulls_returns}",
    )

    invalid_ranges = int(
        (df_orders["quantity"] <= 0).sum()
        + (df_orders["unit_price"] <= 0).sum()
        + ((df_orders["discount_pct"] < 0) | (df_orders["discount_pct"] > 1)).sum()
        + (df_returns["return_qty"] <= 0).sum()
        + (df_returns["refund_amount"] < 0).sum()
        + (df_returns["days_to_return"] < 0).sum()
    )
    record(
        "T03",
        "Valid value ranges for quantities, prices, discounts, refunds, and return days",
        invalid_ranges == 0,
        f"Out-of-range cell count = {invalid_ranges}",
    )

    conn = sqlite3.connect(db_path)
    try:
        sql_totals = pd.read_sql_query(
            "SELECT ROUND(SUM(net_amount), 2) AS net_sales FROM fact_orders", conn
        )
        sql_refunds = pd.read_sql_query(
            "SELECT ROUND(SUM(refund_amount), 2) AS total_refund FROM fact_returns", conn
        )
    finally:
        conn.close()

    py_net_sales = round(float(df_orders["net_amount"].sum()), 2)
    sql_net_sales = round(float(sql_totals["net_sales"].iloc[0]), 2)
    py_refund = round(float(df_returns["refund_amount"].sum()), 2)
    sql_refund = round(float(sql_refunds["total_refund"].iloc[0]), 2)
    diff_sales = abs(py_net_sales - sql_net_sales)
    diff_refund = abs(py_refund - sql_refund)
    record(
        "T04",
        "Python totals equal SQLite SQL totals",
        diff_sales <= 0.01 and diff_refund <= 0.01,
        f"NetSales py={py_net_sales} sql={sql_net_sales}; Refund py={py_refund} sql={sql_refund}",
    )

    missing_fk_orders_date = int((~df_orders["date_key"].isin(df_date["date_key"])).sum())
    missing_fk_orders_cust = int((~df_orders["customer_id"].isin(df_cust["customer_id"])).sum())
    missing_fk_orders_prod = int((~df_orders["product_id"].isin(df_prod["product_id"])).sum())
    missing_fk_ret_order = int((~df_returns["order_id"].isin(df_orders["order_id"])).sum())
    missing_fk_ret_date = int((~df_returns["date_key"].isin(df_date["date_key"])).sum())
    missing_fk_ret_cust = int((~df_returns["customer_id"].isin(df_cust["customer_id"])).sum())
    missing_fk_ret_prod = int((~df_returns["product_id"].isin(df_prod["product_id"])).sum())
    missing_fk_ret_reason = int((~df_returns["reason_id"].isin(df_reason["reason_id"])).sum())
    fk_total_missing = (
        missing_fk_orders_date
        + missing_fk_orders_cust
        + missing_fk_orders_prod
        + missing_fk_ret_order
        + missing_fk_ret_date
        + missing_fk_ret_cust
        + missing_fk_ret_prod
        + missing_fk_ret_reason
    )
    record(
        "T05",
        "Every fact row has matching dimension and parent order rows",
        fk_total_missing == 0,
        f"Unmatched FK references = {fk_total_missing}",
    )

    orphan_logged_row = df_qlog[df_qlog["issue"].str.contains("Orphan return", case=False, na=False)]
    orphan_logged_count = int(orphan_logged_row["rows_affected"].sum()) if not orphan_logged_row.empty else -1
    partial_count = int((df_returns["return_type"] == "Partial").sum())
    repeated_orders = int((df_returns.groupby("order_id").size() > 1).sum())
    audit_ok = (len(df_orphans) == orphan_logged_count) and (len(df_orphans) > 0) and (partial_count > 0) and (repeated_orders > 0)
    record(
        "T06",
        "Orphan returns reported, partial returns and repeated returns covered",
        audit_ok,
        f"Orphans={len(df_orphans)} (logged={orphan_logged_count}), Partial={partial_count}, RepeatedOrders={repeated_orders}",
    )

    df_res = pd.DataFrame(results)
    df_res.to_csv(reports_dir / "test_results.csv", index=False)

    all_passed = all(r["status"] == "PASS" for r in results)
    if not all_passed:
        sys.exit(1)


if __name__ == "__main__":
    main()
