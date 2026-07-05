import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from itertools import combinations
from collections import Counter

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(page_title="Product Analysis", page_icon="📦", layout="wide")

st.title("📦 Product Analysis")
st.markdown("Analyze product performance and product recommendations.")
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
# KPI CARDS
# --------------------------------------------------

total_products = df["Description"].nunique()

products_sold = df["Quantity"].sum()

total_revenue = df["Revenue"].sum()

col1, col2, col3 = st.columns(3)

col1.metric("Unique Products", total_products)

col2.metric("Products Sold", f"{products_sold:,}")

col3.metric("Revenue", f"{total_revenue:,.2f}")

st.divider()

# --------------------------------------------------
# TOP PRODUCTS BY REVENUE
# --------------------------------------------------

st.subheader("🏆 Top 10 Products by Revenue")

top_products = (
    df.groupby("Description")["Revenue"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

fig, ax = plt.subplots(figsize=(10,6))

ax.barh(top_products.index, top_products.values)

ax.invert_yaxis()

ax.set_xlabel("Revenue")
ax.set_ylabel("Product")

st.pyplot(fig)

# --------------------------------------------------
# TOP PRODUCTS BY QUANTITY
# --------------------------------------------------

st.subheader("📈 Top 10 Products by Quantity Sold")

top_quantity = (
    df.groupby("Description")["Quantity"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

fig, ax = plt.subplots(figsize=(10,6))

ax.barh(top_quantity.index, top_quantity.values)

ax.invert_yaxis()

ax.set_xlabel("Quantity Sold")

st.pyplot(fig)

# --------------------------------------------------
# CREATE PRODUCT PAIRS
# --------------------------------------------------

invoice_products = (
    df.groupby("InvoiceNo")["Description"]
      .apply(list)
)

pairs = []

for products in invoice_products:

    unique_products = list(set(products))

    for pair in combinations(unique_products, 2):

        pairs.append(tuple(sorted(pair)))

pair_counts = Counter(pairs)

pair_df = pd.DataFrame(
    pair_counts.items(),
    columns=["Pair", "Count"]
)

pair_df[["Product1", "Product2"]] = pd.DataFrame(
    pair_df["Pair"].tolist(),
    index=pair_df.index
)

pair_df.drop(columns="Pair", inplace=True)

pair_df = pair_df.sort_values(
    by="Count",
    ascending=False
)

# --------------------------------------------------
# FREQUENTLY BOUGHT TOGETHER
# --------------------------------------------------

st.subheader("🤝 Frequently Bought Together")

st.dataframe(pair_df.head(15), use_container_width=True)

# --------------------------------------------------
# PRODUCT RECOMMENDATION
# --------------------------------------------------

st.subheader("🎯 Product Recommendation")

product = st.selectbox(
    "Select a Product",
    sorted(df["Description"].dropna().unique())
)

def recommend_products(product_name):

    recommendations = pair_df[
        (pair_df["Product1"] == product_name) |
        (pair_df["Product2"] == product_name)
    ].sort_values(
        by="Count",
        ascending=False
    )

    result = []

    for _, row in recommendations.iterrows():

        if row["Product1"] == product_name:
            result.append(row["Product2"])
        else:
            result.append(row["Product1"])

    return result[:5]

if st.button("Show Recommendations"):

    recommendations = recommend_products(product)

    if recommendations:

        st.success("Recommended Products")

        for i, item in enumerate(recommendations, start=1):
            st.write(f"{i}. {item}")

    else:

        st.warning("No recommendations found for this product.")

# --------------------------------------------------
# BUSINESS INSIGHTS
# --------------------------------------------------

st.divider()

st.subheader("📌 Business Insights")

st.markdown("""
- Top-selling products generate a significant portion of total revenue.
- Frequently bought together products indicate cross-selling opportunities.
- Bundle offers can be created using common product pairs.
- High-demand products should be prioritized for inventory management.
- Product recommendations can improve the customer shopping experience and increase average order value.
""")