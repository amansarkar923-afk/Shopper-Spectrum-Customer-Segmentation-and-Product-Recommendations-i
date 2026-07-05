import streamlit as st

st.set_page_config(
    page_title="About",
    page_icon="ℹ️",
    layout="wide"
)

st.title("ℹ️ About This Project")

st.markdown("""
Welcome to the **Shopper Spectrum: Customer Segmentation and Product Recommendations in E-Commerce**.

This interactive dashboard was developed to analyze retail sales data, understand customer purchasing behaviour, perform RFM segmentation, and provide product recommendations using transaction data.
""")

st.divider()


st.header("🎯 Project Objective")

st.markdown("""
The primary objectives of this project are:

- Analyze retail sales performance.
- Identify sales trends over time.
- Discover best-selling products.
- Understand customer purchasing behaviour.
- Segment customers using RFM Analysis.
- Recommend products based on Frequently Bought Together analysis.
- Present insights through an interactive Streamlit dashboard.
""")



st.header("📂 Dataset Information")

st.markdown("""
**Dataset:** Online Retail Dataset

The dataset contains transactional records of a UK-based online retail store.

### Dataset Features

- Invoice Number
- Stock Code
- Product Description
- Quantity
- Invoice Date
- Unit Price
- Customer ID
- Country

### Data Cleaning Performed

- Removed missing Customer IDs
- Removed duplicate records
- Removed cancelled invoices
- Removed negative quantities
- Removed zero unit prices
- Converted Invoice Date to datetime format
- Created Revenue column
""")



st.header("📊 Dashboard Features")

st.markdown("""
### 🏠 Home
- Dashboard overview
- KPI Cards
- Revenue trend
- Top countries
- Top products
- Top customers

### 📊 Sales Analysis
- Revenue trend
- Country-wise sales
- Weekday analysis
- Hourly sales
- Revenue distribution

### 📦 Product Analysis
- Top products
- Quantity sold
- Frequently Bought Together
- Product Recommendation

### 👥 Customer Analysis
- Customer KPIs
- Top customers
- Revenue distribution
- Customer search
- Download customer summary

### ⭐ RFM Analysis
- RFM Table
- Customer Segmentation
- Champions
- At Risk Customers
- Lost Customers
- Download RFM Data
""")



st.header("🛠️ Technologies Used")

st.markdown("""
- Python
- Streamlit
- Pandas
- NumPy
- Matplotlib
- Collections
""")



st.header("💡 Key Business Insights")

st.markdown("""
- United Kingdom contributes the highest sales revenue.
- A small percentage of customers generate a large portion of total revenue.
- Most transactions are of low value, while a few high-value purchases contribute significantly to overall sales.
- Champion customers are valuable and should be rewarded through loyalty programs.
- At Risk and Lost customers can be targeted using retention campaigns.
- Frequently Bought Together products can be bundled to increase average order value.
- Seasonal and monthly sales trends can help optimize inventory planning.
""")



st.header("🚀 Future Improvements")

st.markdown("""
Possible enhancements include:

- Machine Learning based product recommendation system
- Sales forecasting
- Customer Lifetime Value (CLV) prediction
- Interactive Plotly visualizations
- Advanced filtering options
- Cloud deployment using Streamlit Community Cloud
""")



st.header("👨‍💻 Author")

st.markdown("""
**Name:** Aman Sarkar
**Email:** amansarkar923@gmail.com
**Tools:** Python, Streamlit, Pandas, Matplotlib
""")

st.divider()

st.success("✅ Thank you for exploring the Shopper Spectrum: Customer Segmentation and Product Recommendations in E-Commerce!")