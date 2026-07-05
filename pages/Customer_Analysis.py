import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Customer Analysis",
    page_icon="👥",
    layout="wide"
)

st.title("👥 Customer Analysis")
st.markdown("Analyze customer purchasing behaviour and spending patterns.")
st.divider()

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():

    df = pd.read_csv(r"C:\Users\amans\OneDrive\Desktop\labmentix\Shopper Spectrum\dataset\online_retail.csv", encoding="ISO-8859-1")

    df.dropna(subset=["CustomerID"], inplace=True)
    df.drop_duplicates(inplace=True)

    df = df[~df["InvoiceNo"].astype(str).str.startswith("C")]
    df = df[df["Quantity"] > 0]
    df = df[df["UnitPrice"] > 0]

    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

    df["Revenue"] = df["Quantity"] * df["UnitPrice"]

    return df

df = load_data()

# --------------------------------------------------
# CUSTOMER SUMMARY
# --------------------------------------------------

customer_summary = df.groupby("CustomerID").agg(
    Revenue=("Revenue", "sum"),
    Orders=("InvoiceNo", "nunique"),
    Quantity=("Quantity", "sum")
).reset_index()

# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

total_customers = customer_summary["CustomerID"].nunique()
avg_customer_revenue = customer_summary["Revenue"].mean()
highest_customer = customer_summary["Revenue"].max()

col1, col2, col3 = st.columns(3)

col1.metric("👥 Total Customers", total_customers)

col2.metric(
    "💰 Avg Revenue / Customer",
    f"{avg_customer_revenue:,.2f}"
)

col3.metric(
    "🏆 Highest Customer Revenue",
    f"{highest_customer:,.2f}"
)

st.divider()

# --------------------------------------------------
# TOP CUSTOMERS
# --------------------------------------------------

st.subheader("🏆 Top 10 Customers by Revenue")

top_customers = (
    customer_summary
    .sort_values("Revenue", ascending=False)
    .head(10)
)

fig, ax = plt.subplots(figsize=(10,5))

ax.bar(
    top_customers["CustomerID"].astype(str),
    top_customers["Revenue"]
)

ax.set_xlabel("Customer ID")
ax.set_ylabel("Revenue")
ax.set_title("Top 10 Customers")

plt.xticks(rotation=45)

st.pyplot(fig)

# --------------------------------------------------
# CUSTOMER REVENUE DISTRIBUTION
# --------------------------------------------------

st.subheader("📊 Customer Revenue Distribution")

plot_df = customer_summary[
    customer_summary["Revenue"] <= customer_summary["Revenue"].quantile(0.99)
]

fig, ax = plt.subplots(figsize=(10,5))

ax.hist(plot_df["Revenue"], bins=40)

ax.set_xlabel("Revenue")
ax.set_ylabel("Number of Customers")

st.pyplot(fig)

# --------------------------------------------------
# TOP CUSTOMERS TABLE
# --------------------------------------------------

st.subheader("📋 Top Customers Table")

st.dataframe(
    top_customers,
    use_container_width=True
)

# --------------------------------------------------
# SEARCH CUSTOMER
# --------------------------------------------------

st.subheader("🔍 Search Customer")

customer_ids = sorted(customer_summary["CustomerID"].astype(int).unique())

selected_customer = st.selectbox(
    "Select Customer ID",
    customer_ids
)

customer_info = customer_summary[
    customer_summary["CustomerID"] == selected_customer
]

st.dataframe(
    customer_info,
    use_container_width=True
)

# --------------------------------------------------
# DOWNLOAD CUSTOMER DATA
# --------------------------------------------------

csv = customer_summary.to_csv(index=False)

st.download_button(
    "📥 Download Customer Summary",
    csv,
    file_name="customer_summary.csv",
    mime="text/csv"
)

# --------------------------------------------------
# BUSINESS INSIGHTS
# --------------------------------------------------

st.divider()

st.subheader("📌 Business Insights")

st.markdown("""
- A small group of customers contributes a large share of total revenue.
- High-value customers should be targeted with loyalty programs and personalized offers.
- The revenue distribution indicates that most customers make relatively small purchases, while a few customers spend significantly more.
- Monitoring customer order frequency helps identify loyal customers and opportunities for retention campaigns.
""")