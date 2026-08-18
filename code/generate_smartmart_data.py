"""
generate_smartmart_data.py

Generates the three SmartMart datasets used throughout
"Python for Data Analysis: From Raw Data to Insights":

  - smartmart_sales.csv   (main transaction dataset, ~1,850 rows)
  - customers.csv         (customer lookup table, used in Ch. 13)
  - products.csv          (product lookup table, used in Ch. 13)

The sales dataset intentionally contains realistic data-quality
problems (missing values, duplicates, inconsistent labels, wrong
data types, suspicious values) so later chapters can teach cleaning
techniques. See Appendix D / the Phase 1 blueprint for the full
list of seeded issues and which chapter addresses each one.

Run with:  python generate_smartmart_data.py
Output:    ./data/smartmart_sales.csv
           ./data/customers.csv
           ./data/products.csv
"""

import random
from datetime import date, timedelta

import numpy as np
import pandas as pd

# ---------------------------------------------------------------
# Reproducibility
# ---------------------------------------------------------------
SEED = 42
random.seed(SEED)
np.random.seed(SEED)

OUTPUT_DIR = "data"

# ---------------------------------------------------------------
# Reference data
# ---------------------------------------------------------------

REGIONS = ["North", "South", "East", "West", "Central"]

CITY_TO_REGION = {
    "Auckland": "North",
    "Hamilton": "North",
    "Wellington": "Central",
    "Palmerston North": "Central",
    "Christchurch": "South",
    "Dunedin": "South",
    "Tauranga": "East",
    "Napier": "East",
}
CITIES = list(CITY_TO_REGION.keys())

# Deliberately inconsistent spellings that will be mixed in
CITY_VARIANTS = {
    "Auckland": ["Auckland", "auckland", "Auckland ", "Auckalnd"],
    "Hamilton": ["Hamilton", "hamilton", "Hamilton "],
    "Wellington": ["Wellington", "wellington", "Welington"],
    "Palmerston North": ["Palmerston North", "palmerston north", "Palmerston  North"],
    "Christchurch": ["Christchurch", "christchurch", "Christchurch "],
    "Dunedin": ["Dunedin", "dunedin"],
    "Tauranga": ["Tauranga", "tauranga", "Tauarnga"],
    "Napier": ["Napier", "napier"],
}

CATEGORY_PRODUCTS = {
    "Electronics": [
        ("Wireless Earbuds", 79.99, 32.00),
        ("Bluetooth Speaker", 59.99, 24.00),
        ("Smartphone Stand", 19.99, 6.50),
        ("Laptop Sleeve", 34.99, 12.00),
        ("USB-C Charger", 24.99, 9.00),
    ],
    "Clothing": [
        ("Men's Running Shirt", 39.99, 14.00),
        ("Women's Yoga Leggings", 49.99, 18.00),
        ("Unisex Hoodie", 64.99, 25.00),
        ("Denim Jacket", 89.99, 34.00),
        ("Wool Beanie", 22.99, 8.00),
    ],
    "Home & Kitchen": [
        ("Stainless Steel Kettle", 54.99, 21.00),
        ("Non-Stick Frying Pan", 44.99, 17.00),
        ("Ceramic Mug Set", 29.99, 10.00),
        ("Bamboo Cutting Board", 24.99, 8.50),
        ("LED Desk Lamp", 34.99, 12.50),
    ],
    "Beauty": [
        ("Moisturising Cream", 27.99, 9.50),
        ("Vitamin C Serum", 32.99, 11.00),
        ("Electric Toothbrush", 49.99, 19.00),
        ("Hair Dryer", 59.99, 22.00),
    ],
    "Sports": [
        ("Yoga Mat", 29.99, 10.50),
        ("Adjustable Dumbbells", 119.99, 48.00),
        ("Running Shoes", 99.99, 38.00),
        ("Water Bottle", 14.99, 4.50),
    ],
    "Groceries": [
        ("Organic Coffee Beans 500g", 18.99, 7.00),
        ("Extra Virgin Olive Oil 1L", 16.99, 6.00),
        ("Protein Bar Box (12)", 22.99, 8.50),
    ],
}

PAYMENT_METHODS = ["Credit Card", "Debit Card", "Cash", "Online Wallet"]
PAYMENT_VARIANTS = {
    "Credit Card": ["Credit Card", "credit card", "Credit card ", "CREDIT CARD"],
    "Debit Card": ["Debit Card", "debit card", "Debit card "],
    "Cash": ["Cash", "cash", "CASH"],
    "Online Wallet": ["Online Wallet", "online wallet", "Online wallet "],
}

SALES_CHANNELS = ["Online", "In-Store"]
CHANNEL_VARIANTS = {
    "Online": ["Online", "online", "ONLINE", "Online "],
    "In-Store": ["In-Store", "in-store", "In store", "IN-STORE"],
}

CUSTOMER_TYPES = ["New", "Returning"]

FIRST_NAMES = [
    "Olivia", "Liam", "Emma", "Noah", "Ava", "Ethan", "Sophia", "Mason",
    "Isabella", "Lucas", "Mia", "Jack", "Amelia", "Henry", "Charlotte",
    "Oliver", "Harper", "William", "Grace", "James", "Ella", "Benjamin",
    "Zoe", "Samuel", "Chloe", "Daniel", "Lily", "Michael", "Ruby", "Leo",
]
LAST_NAMES = [
    "Smith", "Wilson", "Brown", "Taylor", "Anderson", "Thomas", "Jackson",
    "White", "Harris", "Martin", "Thompson", "Clarke", "Robinson", "Walker",
    "Hall", "Young", "King", "Wright", "Scott", "Green", "Baker", "Adams",
    "Nelson", "Carter", "Mitchell",
]

AGE_GROUPS = ["18-24", "25-34", "35-44", "45-54", "55-64", "65+"]
LOYALTY_LEVELS = ["Bronze", "Silver", "Gold", "Platinum"]

START_DATE = date(2023, 1, 1)
END_DATE = date(2023, 12, 31)
DATE_RANGE_DAYS = (END_DATE - START_DATE).days


def random_date():
    """Return a random date between START_DATE and END_DATE, weighted
    slightly toward November/December to simulate a holiday sales bump."""
    offset = random.randint(0, DATE_RANGE_DAYS)
    d = START_DATE + timedelta(days=offset)
    if d.month in (11, 12) and random.random() < 0.35:
        # resample toward the holiday period for a realistic seasonal bump
        offset2 = random.randint(
            (date(2023, 11, 1) - START_DATE).days,
            (date(2023, 12, 31) - START_DATE).days,
        )
        d = START_DATE + timedelta(days=offset2)
    return d


def messy_date_string(d):
    """Return the date as one of several plausible string formats,
    since Order_Date is stored as text on purpose (teaching point)."""
    fmt = random.choices(
        ["%Y-%m-%d", "%d/%m/%Y", "%d-%b-%Y"],
        weights=[0.75, 0.20, 0.05],
    )[0]
    return d.strftime(fmt)


# ---------------------------------------------------------------
# Build customers.csv
# ---------------------------------------------------------------

def build_customers(n_customers=450):
    rows = []
    used_names = set()
    for i in range(1, n_customers + 1):
        cust_id = f"CUST-{i:04d}"
        while True:
            name = f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"
            key = (cust_id, name)
            if key not in used_names:
                used_names.add(key)
                break
        join_date = START_DATE - timedelta(days=random.randint(0, 900))
        rows.append(
            {
                "Customer_ID": cust_id,
                "Customer_Name": name,
                "Age_Group": random.choice(AGE_GROUPS),
                "Loyalty_Level": random.choices(
                    LOYALTY_LEVELS, weights=[0.40, 0.30, 0.20, 0.10]
                )[0],
                "Join_Date": join_date.strftime("%Y-%m-%d"),
            }
        )
    return pd.DataFrame(rows)


# ---------------------------------------------------------------
# Build products.csv
# ---------------------------------------------------------------

def build_products():
    suppliers = [
        "NorthPeak Supply Co.", "Everline Traders", "BlueHarbor Wholesale",
        "Summit Distribution", "Coastal Goods Ltd.", "Rivergate Imports",
    ]
    rows = []
    for category, products in CATEGORY_PRODUCTS.items():
        for name, price, cost in products:
            rows.append(
                {
                    "Product": name,
                    "Category": category,
                    "Supplier": random.choice(suppliers),
                    "Cost": cost,
                }
            )
    return pd.DataFrame(rows)


# ---------------------------------------------------------------
# Build smartmart_sales.csv
# ---------------------------------------------------------------

def build_sales(customers_df, n_rows=1850):
    all_products = [
        (name, cat, price)
        for cat, plist in CATEGORY_PRODUCTS.items()
        for name, price, cost in plist
    ]

    customer_ids = customers_df["Customer_ID"].tolist()
    customer_names = dict(
        zip(customers_df["Customer_ID"], customers_df["Customer_Name"])
    )

    rows = []
    for i in range(1, n_rows + 1):
        order_id = f"SM-{10000 + i}"
        d = random_date()

        cust_id = random.choice(customer_ids)
        cust_name = customer_names[cust_id]

        product_name, category, unit_price = random.choice(all_products)

        city_clean = random.choice(CITIES)
        region = CITY_TO_REGION[city_clean]

        quantity = random.choices(
            [1, 2, 3, 4, 5], weights=[0.45, 0.25, 0.15, 0.10, 0.05]
        )[0]

        discount = random.choices(
            [0.0, 0.05, 0.10, 0.15, 0.20, 0.30],
            weights=[0.45, 0.15, 0.15, 0.10, 0.10, 0.05],
        )[0]

        revenue = round(quantity * unit_price * (1 - discount), 2)

        payment_method = random.choice(PAYMENT_METHODS)
        sales_channel = random.choices(
            SALES_CHANNELS, weights=[0.55, 0.45]
        )[0]

        customer_type = random.choices(
            CUSTOMER_TYPES, weights=[0.35, 0.65]
        )[0]

        rating = round(np.random.normal(loc=4.1, scale=0.8), 1)
        rating = max(1.0, min(5.0, rating))

        rows.append(
            {
                "Order_ID": order_id,
                "Order_Date": messy_date_string(d),
                "Customer_ID": cust_id,
                "Customer_Name": cust_name,
                "Product": product_name,
                "Category": category,
                "Quantity": quantity,
                "Unit_Price": unit_price,
                "Discount": discount,
                "Revenue": revenue,
                "Payment_Method": payment_method,
                "Sales_Channel": sales_channel,
                "City": city_clean,
                "Region": region,
                "Customer_Type": customer_type,
                "Rating": rating,
            }
        )

    df = pd.DataFrame(rows)

    # -----------------------------------------------------------
    # Seed deliberate data-quality issues (see Consistency Record,
    # Phase 1 blueprint section 11, for the full mapping to chapters)
    # -----------------------------------------------------------

    n = len(df)
    idx = np.arange(n)

    # 1. Missing Customer_Name (~3%)
    missing_name_idx = np.random.choice(idx, size=int(n * 0.03), replace=False)
    df.loc[missing_name_idx, "Customer_Name"] = np.nan

    # 2. Missing Discount (~4%) -- represented as NaN, not 0
    missing_discount_idx = np.random.choice(idx, size=int(n * 0.04), replace=False)
    df.loc[missing_discount_idx, "Discount"] = np.nan

    # 3. Missing Rating (~5%)
    missing_rating_idx = np.random.choice(idx, size=int(n * 0.05), replace=False)
    df.loc[missing_rating_idx, "Rating"] = np.nan

    # 4. Out-of-range Rating outliers (a handful of data-entry errors, e.g. 6.0)
    bad_rating_idx = np.random.choice(idx, size=6, replace=False)
    df.loc[bad_rating_idx, "Rating"] = [6.0, 5.5, 6.5, 0.0, 5.8, 7.0]

    # 5. Inconsistent Payment_Method casing/spacing
    def messy_payment(v):
        if random.random() < 0.30:
            return random.choice(PAYMENT_VARIANTS[v])
        return v

    df["Payment_Method"] = df["Payment_Method"].apply(messy_payment)

    # 6. Inconsistent Sales_Channel casing/spacing
    def messy_channel(v):
        if random.random() < 0.30:
            return random.choice(CHANNEL_VARIANTS[v])
        return v

    df["Sales_Channel"] = df["Sales_Channel"].apply(messy_channel)

    # 7. Inconsistent City spelling/casing
    def messy_city(v):
        if random.random() < 0.25:
            return random.choice(CITY_VARIANTS[v])
        return v

    df["City"] = df["City"].apply(messy_city)

    # 8. Inconsistent Category labels (casing/whitespace) on a subset of rows
    def messy_category(v):
        if random.random() < 0.10:
            choice = random.choice([v.lower(), v.upper(), f"{v} ", f" {v}"])
            return choice
        return v

    df["Category"] = df["Category"].apply(messy_category)

    # 9. Suspicious quantities: a few zeros and a couple of unusually high values
    suspicious_qty_idx = np.random.choice(idx, size=8, replace=False)
    df.loc[suspicious_qty_idx[:4], "Quantity"] = 0
    df.loc[suspicious_qty_idx[4:], "Quantity"] = [25, 40, 30, 50]

    # 10. Quantity stored as non-numeric text for a handful of rows.
    #     This forces the whole column to load as an "object" dtype instead
    #     of a number, which is exactly the wrong-dtype problem Ch. 9 teaches
    #     readers to fix with pd.to_numeric(..., errors="coerce").
    text_qty_idx = np.random.choice(idx, size=8, replace=False)
    df["Quantity"] = df["Quantity"].astype(object)
    text_labels = ["one", "two", "5 units", "3 units", "N/A", "unknown", "four", "6 units"]
    for pos, label in zip(text_qty_idx, text_labels):
        df.loc[pos, "Quantity"] = label

    # 11. Revenue mismatches: a few rows where Revenue doesn't match the
    #     Quantity x Unit_Price x (1-Discount) formula (data-entry errors)
    mismatch_idx = np.random.choice(idx, size=12, replace=False)
    df.loc[mismatch_idx, "Revenue"] = df.loc[mismatch_idx, "Revenue"] * 1.5

    # 12. Duplicate rows: exact duplicates of some existing transactions
    dup_sample = df.sample(n=25, random_state=SEED).copy()
    df = pd.concat([df, dup_sample], ignore_index=True)

    # 13. Near-duplicate Order_IDs (same order re-entered with different case)
    #     -- represented by duplicating a few rows but leaving Order_ID intact,
    #     which is exactly what students will detect with duplicated().

    # Shuffle final row order so duplicates aren't obviously adjacent
    df = df.sample(frac=1, random_state=SEED).reset_index(drop=True)

    return df


def main():
    import os

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    customers_df = build_customers()
    products_df = build_products()
    sales_df = build_sales(customers_df)

    customers_path = os.path.join(OUTPUT_DIR, "customers.csv")
    products_path = os.path.join(OUTPUT_DIR, "products.csv")
    sales_path = os.path.join(OUTPUT_DIR, "smartmart_sales.csv")

    customers_df.to_csv(customers_path, index=False)
    products_df.to_csv(products_path, index=False)
    sales_df.to_csv(sales_path, index=False)

    print(f"customers.csv       -> {len(customers_df):,} rows")
    print(f"products.csv        -> {len(products_df):,} rows")
    print(f"smartmart_sales.csv -> {len(sales_df):,} rows")
    print("\nDone. Files written to:", os.path.abspath(OUTPUT_DIR))


if __name__ == "__main__":
    main()
