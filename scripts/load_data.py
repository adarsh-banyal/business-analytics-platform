import pandas as pd
from sqlalchemy import create_engine

# ---------------------------
# DB CONNECTION CONFIG
# ---------------------------
username = "postgres"
password = "root"
host = "localhost"
port = "5432"
database = "business_analytics"

engine = create_engine(
    f"postgresql://{username}:{password}@{host}:{port}/{database}"
)

# ---------------------------
# LOAD CSV
# ---------------------------
df = pd.read_csv("data/superstore.csv", encoding="latin1")

# ---------------------------
# DATA CLEANING
# ---------------------------
df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True, errors="coerce")
df["Ship Date"] = pd.to_datetime(df["Ship Date"], dayfirst=True, errors="coerce")

# ---------------------------
# CREATE ORDERS TABLE DF
# ---------------------------
orders_df = df[[
    "Order ID",
    "Order Date",
    "Ship Date",
    "Customer ID",
    "Product ID",
    "Region",
    "Sales",
    "Profit",
    "Quantity"
]].copy()

orders_df.columns = [
    "order_id",
    "order_date",
    "ship_date",
    "customer_id",
    "product_id",
    "region",
    "sales",
    "profit",
    "quantity"
]

# ---------------------------
# CREATE CUSTOMERS TABLE DF
# ---------------------------
customers_df = df[[
    "Customer ID",
    "Segment",
    "City",
    "State"
]].drop_duplicates()

customers_df.columns = [
    "customer_id",
    "segment",
    "city",
    "state"
]

# ---------------------------
# CREATE PRODUCTS TABLE DF
# ---------------------------
products_df = df[[
    "Product ID",
    "Category",
    "Sub-Category"
]].drop_duplicates()

products_df.columns = [
    "product_id",
    "category",
    "sub_category"
]

# ---------------------------
# LOAD INTO POSTGRES
# ---------------------------
orders_df.to_sql("orders", engine, if_exists="append", index=False)
customers_df.to_sql("customers", engine, if_exists="append", index=False)
products_df.to_sql("products", engine, if_exists="append", index=False)

print("✅ Data Loaded Successfully")