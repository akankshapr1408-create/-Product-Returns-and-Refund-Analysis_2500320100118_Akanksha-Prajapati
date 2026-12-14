from datetime import date, timedelta
from pathlib import Path
import random
import pandas as pd


def main():
    random.seed(42)

    base_dir = Path(__file__).resolve().parent.parent
    raw_dir = base_dir / "data" / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)

    region_cities = {
        "North": ["Delhi", "Jaipur", "Lucknow", "Chandigarh"],
        "South": ["Bengaluru", "Chennai", "Hyderabad", "Kochi"],
        "East": ["Kolkata", "Patna", "Bhubaneswar", "Guwahati"],
        "West": ["Mumbai", "Pune", "Ahmedabad", "Surat"],
    }
    segments = ["Consumer", "Corporate", "Home Office"]
    first_names = [
        "Aarav", "Ananya", "Rohan", "Priya", "Vikram", "Neha", "Kabir", "Sneha",
        "Arjun", "Pooja", "Rahul", "Kavya", "Aditya", "Meera", "Siddharth", "Riya",
    ]
    last_names = [
        "Sharma", "Verma", "Patel", "Nair", "Gupta", "Singh", "Iyer", "Mehta",
        "Joshi", "Reddy", "Das", "Kulkarni", "Bhat", "Choudhary", "Mishra", "Rao",
    ]

    customers = []
    signup_start = date(2022, 1, 1)
    for i in range(1, 401):
        region = random.choice(list(region_cities.keys()))
        city = random.choice(region_cities[region])
        signup = signup_start + timedelta(days=random.randint(0, 700))
        customers.append({
            "customer_id": f"C{i:04d}",
            "customer_name": f"{random.choice(first_names)} {random.choice(last_names)}",
            "segment": random.choices(segments, weights=[0.55, 0.25, 0.20])[0],
            "region": region,
            "city": city,
            "signup_date": signup.strftime("%Y-%m-%d"),
        })

    for idx in random.sample(range(len(customers)), 16):
        val = customers[idx]["region"]
        customers[idx]["region"] = f" {val.lower()}" if idx % 2 == 0 else f"{val.upper()} "

    df_customers = pd.DataFrame(customers)
    df_customers.to_csv(raw_dir / "dim_customers.csv", index=False)

    product_catalog = [
        ("Wireless Earbuds Pro", "Electronics", "Audio", 2499.0, 1450.0, 0.17),
        ("Bluetooth Speaker Mini", "Electronics", "Audio", 1799.0, 1020.0, 0.13),
        ("USB-C Fast Charger 65W", "Electronics", "Power", 1299.0, 680.0, 0.10),
        ("Smart Fitness Band", "Electronics", "Wearables", 2999.0, 1750.0, 0.21),
        ("Mechanical Keyboard TKL", "Electronics", "Peripherals", 3499.0, 2100.0, 0.15),
        ("Wireless Optical Mouse", "Electronics", "Peripherals", 899.0, 470.0, 0.09),
        ("Portable SSD 500GB", "Electronics", "Storage", 4599.0, 3100.0, 0.11),
        ("Webcam HD 1080p", "Electronics", "Peripherals", 2199.0, 1280.0, 0.18),

        ("Slim Fit Cotton Shirt", "Apparel", "Topwear", 1199.0, 560.0, 0.26),
        ("Denim Stretch Jeans", "Apparel", "Bottomwear", 1899.0, 910.0, 0.29),
        ("Hooded Fleece Sweatshirt", "Apparel", "Winterwear", 1599.0, 780.0, 0.24),
        ("Floral Summer Dress", "Apparel", "Ethnic & Casual", 2199.0, 1050.0, 0.32),
        ("Linen Casual Trousers", "Apparel", "Bottomwear", 1699.0, 820.0, 0.22),
        ("Polo Collar T-Shirt", "Apparel", "Topwear", 799.0, 360.0, 0.18),
        ("Tailored Formal Blazer", "Apparel", "Outerwear", 3999.0, 2050.0, 0.27),
        ("Kurta Cotton Set", "Apparel", "Ethnic & Casual", 1499.0, 690.0, 0.21),

        ("Running Cushion Shoes", "Footwear", "Sports Shoes", 2899.0, 1520.0, 0.25),
        ("Canvas Everyday Sneakers", "Footwear", "Casual Shoes", 1599.0, 790.0, 0.23),
        ("Leather Formal Loafers", "Footwear", "Formal Shoes", 2699.0, 1410.0, 0.20),
        ("Trail Trekking Boots", "Footwear", "Outdoor", 3599.0, 1950.0, 0.22),
        ("Memory Foam Slides", "Footwear", "Sandals", 699.0, 310.0, 0.12),
        ("Knitted Walking Shoes", "Footwear", "Casual Shoes", 2199.0, 1120.0, 0.24),
        ("Ankle Sports Socks Pack", "Footwear", "Footwear Care", 449.0, 180.0, 0.08),
        ("Heel Comfort Sandals", "Footwear", "Sandals", 1399.0, 670.0, 0.26),

        ("Non-Stick Frypan 24cm", "Home & Kitchen", "Cookware", 1299.0, 640.0, 0.11),
        ("Electric Kettle 1.5L", "Home & Kitchen", "Appliances", 1499.0, 820.0, 0.16),
        ("Ceramic Coffee Mug Set", "Home & Kitchen", "Dining", 699.0, 310.0, 0.19),
        ("Insulated Steel Flask", "Home & Kitchen", "Drinkware", 899.0, 420.0, 0.09),
        ("Cotton Bedsheet Queen", "Home & Kitchen", "Bedding", 1599.0, 790.0, 0.14),
        ("Air Fryer Basket 4L", "Home & Kitchen", "Appliances", 4999.0, 2950.0, 0.15),
        ("Spice Rack 12-Jar Set", "Home & Kitchen", "Storage", 1099.0, 520.0, 0.12),
        ("LED Desk Study Lamp", "Home & Kitchen", "Lighting", 1199.0, 590.0, 0.13),

        ("Laptop Backpack 15.6in", "Accessories", "Bags", 1799.0, 890.0, 0.10),
        ("Polarized Sunglasses", "Accessories", "Eyewear", 999.0, 420.0, 0.14),
        ("Leather Bifold Wallet", "Accessories", "Wallets", 799.0, 350.0, 0.08),
        ("Analog Wrist Watch", "Accessories", "Watches", 2299.0, 1180.0, 0.15),
        ("Canvas Travel Duffle", "Accessories", "Bags", 1999.0, 1020.0, 0.11),
        ("Silicone Phone Case", "Accessories", "Mobile Gear", 399.0, 140.0, 0.07),
        ("Braided Nylon Watch Strap", "Accessories", "Watches", 499.0, 190.0, 0.12),
        ("Anti-Theft Crossbody Sling", "Accessories", "Bags", 1299.0, 610.0, 0.09),
    ]

    products = []
    product_return_prob = {}
    for idx, (name, cat, sub, price, cost, prob) in enumerate(product_catalog, start=1):
        pid = f"P{idx:03d}"
        products.append({
            "product_id": pid,
            "product_name": name,
            "category": cat,
            "sub_category": sub,
            "unit_price": price,
            "unit_cost": cost,
        })
        product_return_prob[pid] = prob

    for idx in random.sample(range(len(products)), 6):
        c = products[idx]["category"]
        products[idx]["category"] = c.lower() if idx % 2 == 0 else f" {c.upper()} "

    df_products = pd.DataFrame(products)
    df_products.to_csv(raw_dir / "dim_products.csv", index=False)

    clean_customer_region = {
        c["customer_id"]: c["region"].strip().title() for c in customers
    }
    clean_product_info = {
        p["product_id"]: (p["category"].strip().title(), p["unit_price"])
        for p in products
    }

    payment_methods = ["UPI", "Credit Card", "Debit Card", "Net Banking", "COD"]
    month_weights = [7, 6, 7, 7, 8, 8, 8, 9, 9, 12, 13, 12]
    start_2024 = date(2024, 1, 1)

    def pick_order_date():
        m = random.choices(range(1, 13), weights=month_weights)[0]
        if m == 2:
            d = random.randint(1, 29)
        elif m in (4, 6, 9, 11):
            d = random.randint(1, 30)
        else:
            d = random.randint(1, 31)
        return date(2024, m, d)

    def format_dirty_date(dt):
        r = random.random()
        if r < 0.03:
            return dt.strftime("%d/%m/%Y")
        if r < 0.06:
            return dt.strftime("%d-%b-%Y")
        if r < 0.08:
            return dt.strftime("%Y/%m/%d")
        return dt.strftime("%Y-%m-%d")

    orders = []
    clean_orders_meta = []
    for i in range(1, 2401):
        oid = f"ORD{i:05d}"
        cust_id = random.choice(customers)["customer_id"]
        prod_id = random.choice(products)["product_id"]
        region = clean_customer_region[cust_id]
        cat, price = clean_product_info[prod_id]
        odt = pick_order_date()
        qty = random.choices([1, 2, 3, 4], weights=[0.58, 0.25, 0.12, 0.05])[0]
        if odt.month in (10, 11, 12):
            disc = random.choices([0.0, 0.05, 0.10, 0.15, 0.20, 0.25], weights=[0.25, 0.15, 0.20, 0.20, 0.12, 0.08])[0]
        else:
            disc = random.choices([0.0, 0.05, 0.10, 0.15, 0.20], weights=[0.45, 0.20, 0.18, 0.12, 0.05])[0]
        pay = random.choices(payment_methods, weights=[0.38, 0.24, 0.16, 0.08, 0.14])[0]

        orders.append({
            "order_id": oid,
            "order_date": format_dirty_date(odt),
            "customer_id": cust_id,
            "product_id": prod_id,
            "region": region,
            "payment_method": pay,
            "quantity": qty,
            "unit_price": price,
            "discount_pct": disc,
            "order_status": "Delivered",
        })
        clean_orders_meta.append({
            "order_id": oid,
            "order_dt": odt,
            "customer_id": cust_id,
            "product_id": prod_id,
            "category": cat,
            "region": region,
            "quantity": qty,
            "unit_price": price,
            "discount_pct": disc,
        })

    reasons_by_cat = {
        "Electronics": ["Defective Item", "Damaged in Transit", "Not as Described", "Wrong Item Shipped", "Changed Mind"],
        "Apparel": ["Wrong Size", "Quality Below Expectation", "Not as Described", "Changed Mind", "Defective Item"],
        "Footwear": ["Wrong Size", "Quality Below Expectation", "Damaged in Transit", "Changed Mind", "Wrong Item Shipped"],
        "Home & Kitchen": ["Damaged in Transit", "Defective Item", "Not as Described", "Missing Parts", "Changed Mind"],
        "Accessories": ["Changed Mind", "Not as Described", "Quality Below Expectation", "Damaged in Transit", "Wrong Item Shipped"],
    }
    reason_weights_by_cat = {
        "Electronics": [0.35, 0.25, 0.18, 0.12, 0.10],
        "Apparel": [0.46, 0.20, 0.16, 0.11, 0.07],
        "Footwear": [0.44, 0.20, 0.14, 0.12, 0.10],
        "Home & Kitchen": [0.34, 0.24, 0.16, 0.14, 0.12],
        "Accessories": [0.30, 0.24, 0.20, 0.14, 0.12],
    }

    returns = []
    return_counter = 1
    repeated_candidates = []

    for idx, meta in enumerate(clean_orders_meta):
        base_prob = product_return_prob[meta["product_id"]]
        if meta["region"] == "West":
            base_prob += 0.03
        elif meta["region"] == "East":
            base_prob += 0.02
        if meta["discount_pct"] >= 0.20:
            base_prob += 0.08
        elif meta["discount_pct"] >= 0.15:
            base_prob += 0.04

        if random.random() < base_prob:
            cat = meta["category"]
            reason = random.choices(reasons_by_cat[cat], weights=reason_weights_by_cat[cat])[0]
            days = random.randint(2, 24)
            rdt = meta["order_dt"] + timedelta(days=days)
            if rdt > date(2025, 1, 20):
                rdt = date(2025, 1, 20)

            qty_ordered = meta["quantity"]
            if qty_ordered >= 2 and random.random() < 0.42:
                ret_qty = random.randint(1, qty_ordered - 1)
                orders[idx]["order_status"] = "Partially Returned"
                if qty_ordered - ret_qty >= 1:
                    repeated_candidates.append((idx, meta, qty_ordered - ret_qty, rdt))
            else:
                ret_qty = qty_ordered
                orders[idx]["order_status"] = "Returned"

            net_unit = meta["unit_price"] * (1.0 - meta["discount_pct"])
            refund = round(ret_qty * net_unit, 2)
            status = random.choices(["Refunded", "Approved", "In Inspection"], weights=[0.82, 0.12, 0.06])[0]
            cond = random.choices(["Unopened", "Opened - Good", "Damaged", "Defective"], weights=[0.22, 0.38, 0.22, 0.18])[0]

            returns.append({
                "return_id": f"RET{return_counter:05d}",
                "order_id": meta["order_id"],
                "return_date": format_dirty_date(rdt),
                "return_qty": ret_qty,
                "refund_amount": refund,
                "return_reason": reason,
                "return_status": status,
                "condition_received": cond,
                "_order_dt": meta["order_dt"],
                "_max_qty": qty_ordered,
                "_net_unit": net_unit,
            })
            return_counter += 1

    for idx, meta, rem_qty, first_rdt in repeated_candidates[:24]:
        second_qty = 1 if rem_qty >= 1 else 0
        if second_qty == 0:
            continue
        second_rdt = first_rdt + timedelta(days=random.randint(2, 7))
        if second_rdt > date(2025, 1, 25):
            second_rdt = date(2025, 1, 25)
        net_unit = meta["unit_price"] * (1.0 - meta["discount_pct"])
        refund = round(second_qty * net_unit, 2)
        cat = meta["category"]
        reason = random.choices(reasons_by_cat[cat], weights=reason_weights_by_cat[cat])[0]
        returns.append({
            "return_id": f"RET{return_counter:05d}",
            "order_id": meta["order_id"],
            "return_date": format_dirty_date(second_rdt),
            "return_qty": second_qty,
            "refund_amount": refund,
            "return_reason": reason,
            "return_status": "Refunded",
            "condition_received": "Opened - Good",
            "_order_dt": meta["order_dt"],
            "_max_qty": meta["quantity"],
            "_net_unit": net_unit,
        })
        return_counter += 1
        if second_qty == rem_qty:
            orders[idx]["order_status"] = "Returned"

    for i in random.sample(range(len(orders)), 25):
        orders[i]["region"] = ""
    for i in random.sample(range(len(orders)), 30):
        orders[i]["discount_pct"] = ""
    for i in random.sample(range(len(orders)), 22):
        if orders[i]["discount_pct"] != "":
            orders[i]["discount_pct"] = 15 if i % 2 == 0 else -0.05
    for i in random.sample(range(len(orders)), 14):
        orders[i]["quantity"] = -abs(int(orders[i]["quantity"]))
    for i in random.sample(range(len(orders)), 10):
        orders[i]["unit_price"] = -abs(float(orders[i]["unit_price"])) if i % 2 == 0 else 0.0
    for i in random.sample(range(len(orders)), 70):
        if orders[i]["region"]:
            orders[i]["region"] = f" {orders[i]['region'].lower()} "
        orders[i]["payment_method"] = orders[i]["payment_method"].lower() + " "

    dup_orders = [dict(orders[i]) for i in random.sample(range(len(orders)), 18)]
    orders_with_dups = orders + dup_orders
    pd.DataFrame(orders_with_dups).to_csv(raw_dir / "raw_orders.csv", index=False)

    valid_len = len(returns)
    for i in random.sample(range(valid_len), 18):
        returns[i]["return_reason"] = ""
    for i in random.sample(range(valid_len), 20):
        returns[i]["condition_received"] = ""
    for i in random.sample(range(valid_len), 40):
        if returns[i]["return_reason"]:
            returns[i]["return_reason"] = f" {returns[i]['return_reason'].lower()} "
        returns[i]["return_status"] = returns[i]["return_status"].upper() + " "
    for i in random.sample(range(valid_len), 10):
        bad_dt = returns[i]["_order_dt"] - timedelta(days=5)
        returns[i]["return_date"] = bad_dt.strftime("%Y-%m-%d")
    for i in random.sample(range(valid_len), 12):
        if i % 2 == 0:
            returns[i]["refund_amount"] = -abs(float(returns[i]["refund_amount"]))
        else:
            returns[i]["refund_amount"] = round(float(returns[i]["refund_amount"]) * 2.5 + 500.0, 2)
    for i in random.sample(range(valid_len), 8):
        returns[i]["return_qty"] = returns[i]["_max_qty"] + 2

    orphan_reasons = ["Defective Item", "Wrong Size", "Damaged in Transit", "Changed Mind"]
    for k in range(1, 13):
        returns.append({
            "return_id": f"RET{return_counter:05d}",
            "order_id": f"ORD99{k:03d}",
            "return_date": f"2024-{random.randint(3, 11):02d}-{random.randint(1, 25):02d}",
            "return_qty": 1,
            "refund_amount": round(random.uniform(500, 2200), 2),
            "return_reason": random.choice(orphan_reasons),
            "return_status": "Pending Audit",
            "condition_received": "Opened - Good",
            "_order_dt": start_2024,
            "_max_qty": 1,
            "_net_unit": 1000.0,
        })
        return_counter += 1

    clean_return_rows = []
    for r in returns:
        clean_return_rows.append({
            "return_id": r["return_id"],
            "order_id": r["order_id"],
            "return_date": r["return_date"],
            "return_qty": r["return_qty"],
            "refund_amount": r["refund_amount"],
            "return_reason": r["return_reason"],
            "return_status": r["return_status"],
            "condition_received": r["condition_received"],
        })

    dup_returns = [dict(clean_return_rows[i]) for i in random.sample(range(valid_len), 10)]
    returns_with_dups = clean_return_rows + dup_returns
    pd.DataFrame(returns_with_dups).to_csv(raw_dir / "raw_returns.csv", index=False)

    print(f"Generated raw data in {raw_dir}")


if __name__ == "__main__":
    main()
