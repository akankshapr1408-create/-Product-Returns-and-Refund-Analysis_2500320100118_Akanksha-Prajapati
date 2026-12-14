from pathlib import Path
import sqlite3
import pandas as pd


def main():
    base_dir = Path(__file__).resolve().parent.parent
    clean_dir = base_dir / "data" / "clean"
    sql_dir = base_dir / "sql"
    db_path = base_dir / "data" / "returns_analysis.db"
    out_dir = base_dir / "reports" / "query_results"
    out_dir.mkdir(parents=True, exist_ok=True)

    if db_path.exists():
        db_path.unlink()

    conn = sqlite3.connect(db_path)
    try:
        conn.execute("PRAGMA foreign_keys = ON;")
        schema_sql = (sql_dir / "schema.sql").read_text(encoding="utf-8")
        conn.executescript(schema_sql)

        load_order = [
            "dim_date",
            "dim_customers",
            "dim_products",
            "dim_reason",
            "fact_orders",
            "fact_returns",
            "orphan_returns",
        ]
        for table_name in load_order:
            df = pd.read_csv(clean_dir / f"{table_name}.csv")
            df.to_sql(table_name, conn, if_exists="append", index=False)

        queries_raw = (sql_dir / "queries.sql").read_text(encoding="utf-8")
        statements = [q.strip() for q in queries_raw.split(";") if q.strip()]

        output_names = [
            "q1_monthly_returns_mom.csv",
            "q2_category_return_rate.csv",
            "q3_product_return_rate.csv",
            "q4_region_return_summary.csv",
            "q5_top_5_return_reasons.csv",
            "q6_discount_band_impact.csv",
            "q7_partial_repeated_and_orphans.csv",
        ]

        for idx, sql_stmt in enumerate(statements):
            fname = output_names[idx] if idx < len(output_names) else f"q{idx + 1}_result.csv"
            df_res = pd.read_sql_query(sql_stmt, conn)
            df_res.to_csv(out_dir / fname, index=False)
            print(f"Saved {fname} ({len(df_res)} rows)")
    finally:
        conn.close()

    print(f"SQLite database created at {db_path}")


if __name__ == "__main__":
    main()
