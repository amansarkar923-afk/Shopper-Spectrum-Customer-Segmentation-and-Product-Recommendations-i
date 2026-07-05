import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title=" Shopper Spectrum: Customer Segmentation and Product Recommendations in E-Commerce",
    page_icon="📊",
    layout="wide"
)

# -----------------------------
# LOAD DATA
# -----------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("C:\\Users\\amans\\OneDrive\\Desktop\\labmentix\\Shopper Spectrum\\dataset\\online_retail.csv", encoding="ISO-8859-1")

    # Data Cleaning
    df.dropna(subset=["CustomerID"], inplace=True)
    df.drop_duplicates(inplace=True)

    df = df[~df["InvoiceNo"].astype(str).str.startswith("C")]
    df = df[df["Quantity"] > 0]
    df = df[df["UnitPrice"] > 0]

    # Date Conversion
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

    # Revenue Column
    df["Revenue"] = df["Quantity"] * df["UnitPrice"]

    # Extra Columns
    df["Year"] = df["InvoiceDate"].dt.year
    df["Month"] = df["InvoiceDate"].dt.month_name()
    df["Hour"] = df["InvoiceDate"].dt.hour
    df["Weekday"] = df["InvoiceDate"].dt.day_name()
    df["YearMonth"] = df["InvoiceDate"].dt.to_period("M").astype(str)

    return df


df = load_data()

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.title("📂 Dashboard")

country = st.sidebar.selectbox(
    "Select Country",
    ["All"] + sorted(df["Country"].unique().tolist())
)

if country != "All":
    df = df[df["Country"] == country]

# -----------------------------
# TITLE
# -----------------------------
st.title("📊 Shopper Spectrum: Customer Segmentation and Product Recommendations in E-Commerce")

st.markdown("""
This dashboard provides insights into retail sales performance,
customer purchasing behaviour, RFM analysis, and product recommendations.
""")

st.divider()

# -----------------------------
# KPI CARDS
# -----------------------------
total_revenue = df["Revenue"].sum()
total_orders = df["InvoiceNo"].nunique()
total_customers = df["CustomerID"].nunique()
total_products = df["Quantity"].sum()
average_order = total_revenue / total_orders

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "💰 Revenue",
    f"{total_revenue:,.2f}"
)

col2.metric(
    "🧾 Orders",
    total_orders
)

col3.metric(
    "👥 Customers",
    total_customers
)

col4.metric(
    "📦 Products Sold",
    f"{total_products:,}"
)

col5.metric(
    "💳 Avg Order",
    f"{average_order:,.2f}"
)

st.divider()

# -----------------------------
# MONTHLY REVENUE
# -----------------------------
monthly_sales = (
    df.groupby("YearMonth")["Revenue"]
    .sum()
)

fig, ax = plt.subplots(figsize=(10,4))

ax.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o"
)

ax.set_title("Monthly Revenue Trend")
ax.set_xlabel("Month")
ax.set_ylabel("Revenue")

plt.xticks(rotation=45)

st.pyplot(fig)

# -----------------------------
# REVENUE DISTRIBUTION
# -----------------------------
st.subheader("Revenue Distribution")

revenue_plot = df[df["Revenue"] <= df["Revenue"].quantile(0.99)]

fig, ax = plt.subplots(figsize=(10,4))

ax.hist(
    revenue_plot["Revenue"],
    bins=40
)

ax.set_title("Revenue Distribution (99% Transactions)")
ax.set_xlabel("Revenue")
ax.set_ylabel("Frequency")

st.pyplot(fig)

# -----------------------------
# TOP COUNTRIES
# -----------------------------
st.subheader("Top 10 Countries")

country_sales = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

fig, ax = plt.subplots(figsize=(10,5))

ax.barh(
    country_sales.index,
    country_sales.values
)

ax.invert_yaxis()

ax.set_xlabel("Revenue")

st.pyplot(fig)

# -----------------------------
# TOP PRODUCTS
# -----------------------------
st.subheader("Top 10 Products")

product_sales = (
    df.groupby("Description")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

fig, ax = plt.subplots(figsize=(10,6))

ax.barh(
    product_sales.index,
    product_sales.values
)

ax.invert_yaxis()

ax.set_xlabel("Revenue")

st.pyplot(fig)

# -----------------------------
# TOP CUSTOMERS
# -----------------------------
st.subheader("Top 10 Customers")

customer_sales = (
    df.groupby("CustomerID")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

fig, ax = plt.subplots(figsize=(10,5))

ax.bar(
    customer_sales.index.astype(str),
    customer_sales.values
)

plt.xticks(rotation=45)

ax.set_xlabel("Customer ID")
ax.set_ylabel("Revenue")

st.pyplot(fig)

# -----------------------------
# FOOTER
# -----------------------------
st.divider()

st.markdown(
"""
###  Dashboard Summary

This dashboard presents:

- Retail Sales Performance
- Customer Purchasing Behaviour
- Revenue Trends
- Product Analysis
- Country-wise Sales
- Customer Insights
- RFM Analysis
- Product Recommendation

**Developed by:** Aman Sarkar
"""
)