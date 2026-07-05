import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(page_title="Sales Analysis", page_icon="📊", layout="wide")

st.title("📊 Sales Analysis")
st.markdown("Analyze sales performance using filters and visualizations.")
st.divider()

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("C:\\Users\\amans\\OneDrive\\Desktop\\labmentix\\Shopper Spectrum\\dataset\\online_retail.csv", encoding="ISO-8859-1")

    # Cleaning
    df.dropna(subset=["CustomerID"], inplace=True)
    df.drop_duplicates(inplace=True)

    df = df[~df["InvoiceNo"].astype(str).str.startswith("C")]
    df = df[df["Quantity"] > 0]
    df = df[df["UnitPrice"] > 0]

    # Feature Engineering
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

    df["Revenue"] = df["Quantity"] * df["UnitPrice"]

    df["Year"] = df["InvoiceDate"].dt.year
    df["Month"] = df["InvoiceDate"].dt.month_name()
    df["Weekday"] = df["InvoiceDate"].dt.day_name()
    df["Hour"] = df["InvoiceDate"].dt.hour
    df["YearMonth"] = df["InvoiceDate"].dt.to_period("M").astype(str)

    return df

df = load_data()

# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.header("Filters")

country = st.sidebar.selectbox(
    "Select Country",
    ["All"] + sorted(df["Country"].unique())
)

if country != "All":
    df = df[df["Country"] == country]

year = st.sidebar.selectbox(
    "Select Year",
    ["All"] + sorted(df["Year"].unique())
)

if year != "All":
    df = df[df["Year"] == year]

month = st.sidebar.selectbox(
    "Select Month",
    ["All"] + sorted(df["Month"].unique())
)

if month != "All":
    df = df[df["Month"] == month]

# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

total_revenue = df["Revenue"].sum()
orders = df["InvoiceNo"].nunique()
avg_order = total_revenue / orders if orders else 0

c1, c2, c3 = st.columns(3)

c1.metric("Revenue", f"{total_revenue:,.2f}")
c2.metric("Orders", orders)
c3.metric("Average Order", f"{avg_order:,.2f}")

st.divider()

# --------------------------------------------------
# Monthly Revenue Trend
# --------------------------------------------------

st.subheader("📈 Monthly Revenue Trend")

monthly_sales = (
    df.groupby("YearMonth")["Revenue"]
      .sum()
)

fig, ax = plt.subplots(figsize=(10,5))

ax.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o"
)

ax.set_xlabel("Month")
ax.set_ylabel("Revenue")
ax.set_title("Monthly Revenue Trend")

plt.xticks(rotation=45)

st.pyplot(fig)

# --------------------------------------------------
# Revenue by Country
# --------------------------------------------------

st.subheader("🌍 Top 10 Countries by Revenue")

country_sales = (
    df.groupby("Country")["Revenue"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

fig, ax = plt.subplots(figsize=(8,5))

ax.barh(
    country_sales.index,
    country_sales.values
)

ax.invert_yaxis()

ax.set_xlabel("Revenue")

st.pyplot(fig)

# --------------------------------------------------
# Revenue by Weekday
# --------------------------------------------------

st.subheader("📅 Revenue by Weekday")

weekday_order = [
    "Monday","Tuesday","Wednesday",
    "Thursday","Friday","Saturday","Sunday"
]

weekday_sales = (
    df.groupby("Weekday")["Revenue"]
      .sum()
      .reindex(weekday_order)
)

fig, ax = plt.subplots(figsize=(8,5))

ax.bar(
    weekday_sales.index,
    weekday_sales.values
)

plt.xticks(rotation=45)

ax.set_ylabel("Revenue")

st.pyplot(fig)

# --------------------------------------------------
# Revenue by Hour
# --------------------------------------------------

st.subheader("⏰ Revenue by Hour")

hourly_sales = (
    df.groupby("Hour")["Revenue"]
      .sum()
)

fig, ax = plt.subplots(figsize=(8,5))

ax.plot(
    hourly_sales.index,
    hourly_sales.values,
    marker="o"
)

ax.set_xlabel("Hour")
ax.set_ylabel("Revenue")

ax.grid(True)

st.pyplot(fig)

# --------------------------------------------------
# Revenue Distribution
# --------------------------------------------------

st.subheader("💰 Revenue Distribution")

revenue_plot = df[
    df["Revenue"] <= df["Revenue"].quantile(0.99)
]

fig, ax = plt.subplots(figsize=(8,5))

ax.hist(
    revenue_plot["Revenue"],
    bins=40
)

ax.set_xlabel("Revenue")
ax.set_ylabel("Frequency")

st.pyplot(fig)

# --------------------------------------------------
# Business Insights
# --------------------------------------------------

st.divider()

st.subheader("📌 Business Insights")

st.markdown("""
- The dashboard allows analysis by **Country, Year, and Month**.
- Revenue trends help identify seasonal sales patterns.
- Country-wise analysis highlights the strongest markets.
- Weekday and hourly analysis can support staffing and marketing decisions.
- Most transactions are low-value, while a small number of high-value transactions contribute significantly to revenue.
""")