from pathlib import Path
import pandas as pd


def parse_mixed_date(series):
    parsed = pd.Series(pd.NaT, index=series.index, dtype="datetime64[ns]")
    for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%d/%m/%Y", "%d-%b-%Y"):
        mask = parsed.isna()
        if not mask.any():
            break
        attempt = pd.to_datetime(series[mask].astype(str).str.strip(), format=fmt, errors="coerce")
        parsed.loc[mask] = attempt
    remaining = parsed.isna()
    if remaining.any():
        parsed.loc[remaining] = pd.to_datetime(series[remaining], dayfirst=True, errors="coerce")
    return parsed


def standardize_payment(val):
    cleaned = str(val).strip().lower()
    mapping = {
        "upi": "UPI",
        "credit card": "Credit Card",
        "debit card": "Debit Card",
        "net banking": "Net Banking",
        "cod": "COD",
    }
    return mapping.get(cleaned, str(val).strip().title())


def main():
    base_dir = Path(__file__).resolve().parent.parent
    raw_dir = base_dir / "data" / "raw"
    clean_dir = base_dir / "data" / "clean"
    reports_dir = base_dir / "reports"
    clean_dir.mkdir(parents=True, exist_ok=True)
    reports_dir.mkdir(parents=True, exist_ok=True)

    log_rows = []

    def add_log(issue, rule_applied, rows_affected):
        log_rows.append({
            "issue": issue,
            "rule_applied": rule_applied,
            "rows_affected": int(rows_affected),
        })

    df_cust = pd.read_csv(raw_dir / "dim_customers.csv", dtype=str)
    raw_cust_region = df_cust["region"].fillna("")
    clean_cust_region = raw_cust_region.str.strip().str.title()
    cust_text_fixes = int((raw_cust_region != clean_cust_region).sum())
    df_cust["region"] = clean_cust_region
    df_cust["customer_name"] = df_cust["customer_name"].str.strip()
    df_cust["segment"] = df_cust["segment"].str.strip().str.title()
    df_cust["city"] = df_cust["city"].str.strip().str.title()
    df_cust["signup_date"] = parse_mixed_date(df_cust["signup_date"]).dt.strftime("%Y-%m-%d")
    add_log(
        "Inconsistent whitespace and casing in dim_customers.region",
        "Trimmed spaces and applied title case to customer region names",
        cust_text_fixes,
    )

    df_prod = pd.read_csv(raw_dir / "dim_products.csv")
    raw_prod_cat = df_prod["category"].astype(str)
    clean_prod_cat = raw_prod_cat.str.strip().str.title()
    prod_text_fixes = int((raw_prod_cat != clean_prod_cat).sum())
    df_prod["category"] = clean_prod_cat
    df_prod["product_name"] = df_prod["product_name"].astype(str).str.strip()
    df_prod["sub_category"] = df_prod["sub_category"].astype(str).str.strip()
    df_prod["unit_price"] = pd.to_numeric(df_prod["unit_price"], errors="coerce").round(2)
    df_prod["unit_cost"] = pd.to_numeric(df_prod["unit_cost"], errors="coerce").round(2)
    add_log(
        "Inconsistent whitespace and casing in dim_products.category",
        "Trimmed spaces and applied title case to product categories",
        prod_text_fixes,
    )

    df_orders = pd.read_csv(raw_dir / "raw_orders.csv", dtype={"order_id": str, "customer_id": str, "product_id": str})

    dup_order_count = int(df_orders.duplicated(subset=["order_id"], keep="first").sum())
    df_orders = df_orders.drop_duplicates(subset=["order_id"], keep="first").copy()
    add_log(
        "Duplicate order_id rows in raw_orders",
        "Kept first occurrence per order_id and removed exact duplicate order records",
        dup_order_count,
    )

    raw_order_dates = df_orders["order_date"].astype(str).str.strip()
    parsed_order_dates = parse_mixed_date(raw_order_dates)
    iso_order_dates = parsed_order_dates.dt.strftime("%Y-%m-%d")
    date_order_fixes = int((raw_order_dates != iso_order_dates).sum())
    df_orders["order_date"] = iso_order_dates
    df_orders["date_key"] = parsed_order_dates.dt.strftime("%Y%m%d").astype(int)
    add_log(
        "Mixed date formats in raw_orders.order_date",
        "Parsed DD/MM/YYYY, DD-MMM-YYYY, and YYYY/MM/DD dates into ISO YYYY-MM-DD",
        date_order_fixes,
    )

    missing_region_mask = df_orders["region"].isna() | (df_orders["region"].astype(str).str.strip() == "")
    missing_region_count = int(missing_region_mask.sum())
    cust_region_map = df_cust.set_index("customer_id")["region"].to_dict()
    df_orders.loc[missing_region_mask, "region"] = df_orders.loc[missing_region_mask, "customer_id"].map(cust_region_map)
    add_log(
        "Missing region values in raw_orders",
        "Backfilled blank order region from matching customer_id in dim_customers",
        missing_region_count,
    )

    raw_reg = df_orders["region"].astype(str)
    clean_reg = raw_reg.str.strip().str.title()
    raw_pay = df_orders["payment_method"].astype(str)
    clean_pay = raw_pay.apply(standardize_payment)
    order_text_fixes = int(((raw_reg != clean_reg) | (raw_pay != clean_pay)).sum())
    df_orders["region"] = clean_reg
    df_orders["payment_method"] = clean_pay
    add_log(
        "Inconsistent casing or spaces in raw_orders region and payment_method",
        "Trimmed whitespace and standardized casing for region and payment_method",
        order_text_fixes,
    )

    df_orders["quantity"] = pd.to_numeric(df_orders["quantity"], errors="coerce")
    neg_qty_mask = df_orders["quantity"] <= 0
    neg_qty_count = int(neg_qty_mask.sum())
    df_orders.loc[neg_qty_mask, "quantity"] = df_orders.loc[neg_qty_mask, "quantity"].abs().clip(lower=1)
    df_orders["quantity"] = df_orders["quantity"].astype(int)
    add_log(
        "Negative or zero quantity in raw_orders",
        "Converted negative order quantities to positive integers using absolute value",
        neg_qty_count,
    )

    prod_price_map = df_prod.set_index("product_id")["unit_price"].to_dict()
    df_orders["unit_price"] = pd.to_numeric(df_orders["unit_price"], errors="coerce")
    bad_price_mask = df_orders["unit_price"].isna() | (df_orders["unit_price"] <= 0)
    bad_price_count = int(bad_price_mask.sum())
    df_orders.loc[bad_price_mask, "unit_price"] = df_orders.loc[bad_price_mask, "product_id"].map(prod_price_map)
    df_orders["unit_price"] = df_orders["unit_price"].round(2)
    add_log(
        "Negative or zero unit_price in raw_orders",
        "Replaced invalid order unit_price with catalog price from dim_products",
        bad_price_count,
    )

    missing_disc_mask = df_orders["discount_pct"].isna() | (df_orders["discount_pct"].astype(str).str.strip() == "")
    missing_disc_count = int(missing_disc_mask.sum())
    df_orders["discount_pct"] = pd.to_numeric(df_orders["discount_pct"], errors="coerce").fillna(0.0)
    add_log(
        "Missing discount_pct values in raw_orders",
        "Replaced blank discount_pct entries with 0.0",
        missing_disc_count,
    )

    bad_disc_mask = (df_orders["discount_pct"] < 0) | (df_orders["discount_pct"] > 1)
    bad_disc_count = int(bad_disc_mask.sum())
    gt_one_mask = df_orders["discount_pct"] > 1
    df_orders.loc[gt_one_mask, "discount_pct"] = df_orders.loc[gt_one_mask, "discount_pct"] / 100.0
    df_orders["discount_pct"] = df_orders["discount_pct"].clip(lower=0.0, upper=0.90).round(4)
    add_log(
        "Out-of-range discount_pct (<0 or >1) in raw_orders",
        "Scaled percentage-format values >1 by 100 and clamped negative values to 0.0",
        bad_disc_count,
    )

    df_orders["gross_amount"] = (df_orders["quantity"] * df_orders["unit_price"]).round(2)
    df_orders["discount_amount"] = (df_orders["gross_amount"] * df_orders["discount_pct"]).round(2)
    df_orders["net_amount"] = (df_orders["gross_amount"] - df_orders["discount_amount"]).round(2)

    df_returns = pd.read_csv(raw_dir / "raw_returns.csv", dtype={"return_id": str, "order_id": str})

    dup_ret_count = int(df_returns.duplicated(subset=["return_id"], keep="first").sum())
    df_returns = df_returns.drop_duplicates(subset=["return_id"], keep="first").copy()
    add_log(
        "Duplicate return_id rows in raw_returns",
        "Kept first occurrence per return_id and removed exact duplicate return records",
        dup_ret_count,
    )

    raw_ret_dates = df_returns["return_date"].astype(str).str.strip()
    parsed_ret_dates = parse_mixed_date(raw_ret_dates)
    iso_ret_dates = parsed_ret_dates.dt.strftime("%Y-%m-%d")
    date_ret_fixes = int((raw_ret_dates != iso_ret_dates).sum())
    df_returns["return_date"] = iso_ret_dates
    add_log(
        "Mixed date formats in raw_returns.return_date",
        "Parsed DD/MM/YYYY, DD-MMM-YYYY, and YYYY/MM/DD return dates into ISO YYYY-MM-DD",
        date_ret_fixes,
    )

    missing_reason_mask = df_returns["return_reason"].isna() | (df_returns["return_reason"].astype(str).str.strip() == "")
    missing_reason_count = int(missing_reason_mask.sum())
    df_returns.loc[missing_reason_mask, "return_reason"] = "Unspecified"
    add_log(
        "Missing return_reason in raw_returns",
        "Filled blank return_reason with Unspecified",
        missing_reason_count,
    )

    missing_cond_mask = df_returns["condition_received"].isna() | (df_returns["condition_received"].astype(str).str.strip() == "")
    missing_cond_count = int(missing_cond_mask.sum())
    df_returns.loc[missing_cond_mask, "condition_received"] = "Not Inspected"
    add_log(
        "Missing condition_received in raw_returns",
        "Filled blank condition_received with Not Inspected",
        missing_cond_count,
    )

    raw_reason = df_returns["return_reason"].astype(str)
    clean_reason = raw_reason.str.strip().str.title()
    reason_fix_map = {
        "Damaged In Transit": "Damaged in Transit",
        "Not As Described": "Not as Described",
    }
    clean_reason = clean_reason.replace(reason_fix_map)
    raw_status = df_returns["return_status"].astype(str)
    clean_status = raw_status.str.strip().str.title()
    ret_text_fixes = int(((raw_reason != clean_reason) | (raw_status != clean_status)).sum())
    df_returns["return_reason"] = clean_reason
    df_returns["return_status"] = clean_status
    df_returns["condition_received"] = df_returns["condition_received"].astype(str).str.strip()
    add_log(
        "Inconsistent casing or spaces in raw_returns text fields",
        "Trimmed whitespace and standardized casing for return_reason and return_status",
        ret_text_fixes,
    )

    valid_order_ids = set(df_orders["order_id"])
    orphan_mask = ~df_returns["order_id"].isin(valid_order_ids)
    df_orphans = df_returns[orphan_mask].copy()
    df_orphans["issue_note"] = "Return without matching order_id in fact_orders"
    orphan_count = len(df_orphans)
    df_returns = df_returns[~orphan_mask].copy()
    add_log(
        "Orphan return rows without matching order_id",
        "Quarantined unmatched returns into orphan_returns.csv without silent deletion",
        orphan_count,
    )

    order_lookup = df_orders.set_index("order_id")[
        ["order_date", "customer_id", "product_id", "quantity", "unit_price", "discount_pct"]
    ]
    df_returns = df_returns.merge(order_lookup, on="order_id", how="left")

    odt_series = pd.to_datetime(df_returns["order_date"])
    rdt_series = pd.to_datetime(df_returns["return_date"])
    early_ret_mask = rdt_series < odt_series
    early_ret_count = int(early_ret_mask.sum())
    rdt_series.loc[early_ret_mask] = odt_series.loc[early_ret_mask] + pd.Timedelta(days=3)
    df_returns["return_date"] = rdt_series.dt.strftime("%Y-%m-%d")
    df_returns["date_key"] = rdt_series.dt.strftime("%Y%m%d").astype(int)
    df_returns["days_to_return"] = (rdt_series - odt_series).dt.days.astype(int)
    add_log(
        "Return date earlier than order date in raw_returns",
        "Adjusted return_date to order_date + 3 days when return_date preceded order_date",
        early_ret_count,
    )

    df_returns["return_qty"] = pd.to_numeric(df_returns["return_qty"], errors="coerce").fillna(1).astype(int)
    over_qty_mask = df_returns["return_qty"] > df_returns["quantity"]
    over_qty_count = int(over_qty_mask.sum())
    df_returns.loc[over_qty_mask, "return_qty"] = df_returns.loc[over_qty_mask, "quantity"]
    add_log(
        "Returned quantity greater than ordered quantity",
        "Capped return_qty at the matching order quantity",
        over_qty_count,
    )

    expected_refund = (
        df_returns["return_qty"] * df_returns["unit_price"] * (1.0 - df_returns["discount_pct"])
    ).round(2)
    df_returns["refund_amount"] = pd.to_numeric(df_returns["refund_amount"], errors="coerce").fillna(-1.0)
    bad_refund_mask = (df_returns["refund_amount"] < 0) | (df_returns["refund_amount"] > expected_refund + 0.01) | over_qty_mask
    bad_refund_count = int(bad_refund_mask.sum())
    df_returns.loc[bad_refund_mask, "refund_amount"] = expected_refund.loc[bad_refund_mask]
    df_returns["refund_amount"] = df_returns["refund_amount"].round(2)
    add_log(
        "Negative or excessive refund_amount in raw_returns",
        "Recomputed invalid refund_amount as return_qty * net_unit_price",
        bad_refund_count,
    )

    df_returns["return_type"] = df_returns.apply(
        lambda row: "Full" if row["return_qty"] >= row["quantity"] else "Partial", axis=1
    )

    reason_groups = {
        "Defective Item": "Product Quality",
        "Quality Below Expectation": "Product Quality",
        "Missing Parts": "Product Quality",
        "Damaged in Transit": "Logistics",
        "Wrong Item Shipped": "Fulfillment",
        "Wrong Size": "Fit & Sizing",
        "Not as Described": "Catalog Accuracy",
        "Changed Mind": "Customer Preference",
        "Unspecified": "Other",
    }
    unique_reasons = sorted(df_returns["return_reason"].unique())
    dim_reason_rows = []
    reason_to_id = {}
    for idx, rname in enumerate(unique_reasons, start=1):
        rid = f"RSN{idx:02d}"
        reason_to_id[rname] = rid
        dim_reason_rows.append({
            "reason_id": rid,
            "return_reason": rname,
            "reason_group": reason_groups.get(rname, "Other"),
        })
    df_reason = pd.DataFrame(dim_reason_rows)
    df_returns["reason_id"] = df_returns["return_reason"].map(reason_to_id)

    all_dates = pd.concat([
        pd.to_datetime(df_orders["order_date"]),
        pd.to_datetime(df_returns["return_date"]),
    ])
    min_dt = min(all_dates.min(), pd.Timestamp("2024-01-01"))
    max_dt = max(all_dates.max(), pd.Timestamp("2025-01-31"))
    date_range = pd.date_range(start=min_dt, end=max_dt, freq="D")
    df_date = pd.DataFrame({
        "date_key": date_range.strftime("%Y%m%d").astype(int),
        "full_date": date_range.strftime("%Y-%m-%d"),
        "year": date_range.year,
        "quarter": date_range.quarter,
        "month": date_range.month,
        "month_name": date_range.strftime("%b"),
        "day_of_week": date_range.strftime("%A"),
        "is_weekend": date_range.day_of_week.isin([5, 6]).astype(int),
    })

    fact_orders_cols = [
        "order_id", "date_key", "order_date", "customer_id", "product_id",
        "region", "payment_method", "quantity", "unit_price", "discount_pct",
        "gross_amount", "discount_amount", "net_amount", "order_status",
    ]
    fact_returns_cols = [
        "return_id", "order_id", "date_key", "return_date", "customer_id",
        "product_id", "reason_id", "return_qty", "refund_amount",
        "return_type", "return_status", "condition_received", "days_to_return",
    ]

    df_date.to_csv(clean_dir / "dim_date.csv", index=False)
    df_cust.to_csv(clean_dir / "dim_customers.csv", index=False)
    df_prod.to_csv(clean_dir / "dim_products.csv", index=False)
    df_reason.to_csv(clean_dir / "dim_reason.csv", index=False)
    df_orders[fact_orders_cols].to_csv(clean_dir / "fact_orders.csv", index=False)
    df_returns[fact_returns_cols].to_csv(clean_dir / "fact_returns.csv", index=False)
    df_orphans.to_csv(clean_dir / "orphan_returns.csv", index=False)

    df_log = pd.DataFrame(log_rows)
    df_log.to_csv(reports_dir / "data_quality_log.csv", index=False)

    print(f"Cleaned files written to {clean_dir}")
    print(f"Quality log written to {reports_dir / 'data_quality_log.csv'}")


if __name__ == "__main__":
    main()
