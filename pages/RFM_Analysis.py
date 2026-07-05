import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="RFM Analysis",
    page_icon="⭐",
    layout="wide"
)

st.title("⭐ RFM Customer Segmentation")
st.markdown("Analyze customer behavior using Recency, Frequency and Monetary analysis.")
st.divider()

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():

    df = pd.read_csv("C:\\Users\\amans\\OneDrive\\Desktop\\labmentix\\Shopper Spectrum\\dataset\\online_retail.csv", encoding="ISO-8859-1")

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
# CREATE RFM TABLE
# --------------------------------------------------

snapshot_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)

rfm = df.groupby("CustomerID").agg({
    "InvoiceDate": lambda x: (snapshot_date - x.max()).days,
    "InvoiceNo": "nunique",
    "Revenue": "sum"
})

rfm.columns = ["Recency", "Frequency", "Monetary"]

# --------------------------------------------------
# RFM SCORING
# --------------------------------------------------

rfm["R_Score"] = pd.qcut(
    rfm["Recency"],
    q=4,
    labels=[4,3,2,1]
).astype(int)

rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    q=4,
    labels=[1,2,3,4]
).astype(int)

rfm["M_Score"] = pd.qcut(
    rfm["Monetary"],
    q=4,
    labels=[1,2,3,4]
).astype(int)

rfm["RFM_Score"] = (
    rfm["R_Score"].astype(str)
    + rfm["F_Score"].astype(str)
    + rfm["M_Score"].astype(str)
)

# --------------------------------------------------
# CUSTOMER SEGMENTATION
# --------------------------------------------------

def segment_customer(row):

    if row["R_Score"] >= 4 and row["F_Score"] >= 4 and row["M_Score"] >= 4:
        return "High-Value Customers"

    elif row["R_Score"] >= 3 and row["F_Score"] >= 3:
        return "Regular Customers"

    elif row["R_Score"] >= 3 and row["F_Score"] <= 2:
        return "Occasional Customers"

    elif row["R_Score"] <= 2 and row["F_Score"] >= 3:
        return "At Risk"

    else:
        return "Lost Customers"

rfm["Segment"] = rfm.apply(segment_customer, axis=1)

# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Customers",
    len(rfm)
)

col2.metric(
    "High-Value Customers",
    len(rfm[rfm["Segment"]=="High-Value Customers"])
)

col3.metric(
    "Lost Customers",
    len(rfm[rfm["Segment"]=="Lost Customers"])
)

st.divider()

# --------------------------------------------------
# SEGMENT DISTRIBUTION
# --------------------------------------------------

st.subheader("🥧 Customer Segment Distribution")

segment_counts = rfm["Segment"].value_counts()

fig, ax = plt.subplots(figsize=(7,7))

ax.pie(
    segment_counts,
    labels=segment_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

ax.set_title("Customer Segments")

st.pyplot(fig)

# --------------------------------------------------
# REVENUE BY SEGMENT
# --------------------------------------------------

st.subheader("📊 Revenue by Segment")

segment_revenue = (
    rfm.groupby("Segment")["Monetary"]
    .sum()
    .sort_values(ascending=False)
)

fig, ax = plt.subplots(figsize=(10,5))

ax.bar(
    segment_revenue.index,
    segment_revenue.values
)

ax.set_ylabel("Revenue")

plt.xticks(rotation=20)

st.pyplot(fig)

# --------------------------------------------------
# RFM TABLE
# --------------------------------------------------

st.subheader("📋 Customer RFM Table")

st.dataframe(
    rfm,
    use_container_width=True
)

# --------------------------------------------------
# CHAMPION CUSTOMERS
# --------------------------------------------------

st.subheader("🏆 Champion Customers")

champions = rfm[
    rfm["Segment"]=="High-Value Customers"
].sort_values(
    "Monetary",
    ascending=False
)

st.dataframe(
    champions.head(10),
    use_container_width=True
)

# --------------------------------------------------
# AT RISK CUSTOMERS
# --------------------------------------------------

st.subheader("⚠️ At Risk Customers")

at_risk = rfm[
    rfm["Segment"]=="At Risk"
]

st.dataframe(
    at_risk.head(10),
    use_container_width=True
)

# --------------------------------------------------
# LOST CUSTOMERS
# --------------------------------------------------

st.subheader("❌ Lost Customers")

lost = rfm[
    rfm["Segment"]=="Lost Customers"
]

st.dataframe(
    lost.head(10),
    use_container_width=True
)

# --------------------------------------------------
# DOWNLOAD BUTTON
# --------------------------------------------------

csv = rfm.to_csv()

st.download_button(
    "📥 Download RFM Data",
    csv,
    "rfm_analysis.csv",
    "text/csv"
)

# --------------------------------------------------
# BUSINESS INSIGHTS
# --------------------------------------------------

st.divider()

st.subheader("📌 Business Insights")

st.markdown("""

### High-Value Customers
- Recently purchased
- Purchase frequently
- Spend the most
- Ideal customers for premium offers

### Regular Customers
- Purchase regularly
- Good candidates for loyalty rewards

### Occasional Customers
- Purchased recently
- Can become loyal customers through targeted marketing

### At Risk
- Previously active customers
- Require re-engagement campaigns

### Lost Customers
- Have not purchased for a long time
- Low purchase frequency
- Consider win-back campaigns

""")