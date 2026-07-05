# 📊 Shopper Spectrum


An interactive **Streamlit Dashboard** built using **Python** to analyze retail sales data, customer purchasing behavior, perform **RFM (Recency, Frequency, Monetary) Analysis**, and generate **Frequently Bought Together** product recommendations.

This project transforms raw transactional data into meaningful business insights through interactive visualizations and customer segmentation.

---

## 📌 Project Overview

The Retail Customer Analytics Dashboard helps businesses understand:

- 📈 Sales performance
- 👥 Customer purchasing behavior
- 📦 Product performance
- ⭐ Customer segmentation using RFM Analysis
- 🤝 Frequently Bought Together products
- 📊 Business insights for decision making

The dashboard is designed to support business users in making data-driven decisions through a clean and interactive interface.

---

## 🎯 Project Objectives

- Clean and preprocess retail transaction data.
- Perform Exploratory Data Analysis (EDA).
- Analyze sales trends and customer behavior.
- Identify top-performing products and customers.
- Segment customers using RFM Analysis.
- Recommend products using Frequently Bought Together analysis.
- Build an interactive dashboard using Streamlit.

---

# 📂 Project Structure

    SHOPPER SPECTRUM /
│
├── app.py
├── data/
│   └── Online_Retail.csv
│
├── pages/
│   ├── 1_Sales_Analysis.py
│   ├── 2_Product_Analysis.py
│   ├── 3_Customer_Analysis.py
│   ├── 4_RFM_Analysis.py
│   └── 5_About.py
│
├── requirements.txt
├── README.md
```

---

# 📊 Dashboard Pages

## 🏠 Home

Provides an overview of the business through:

- KPI Cards
- Monthly Revenue Trend
- Revenue Distribution
- Top Countries
- Top Products
- Top Customers

---

## 📊 Sales Analysis

Includes:

- Revenue KPIs
- Monthly Revenue Trend
- Country-wise Revenue
- Revenue by Weekday
- Revenue by Hour
- Revenue Distribution

---

## 📦 Product Analysis

Provides:

- Top Products by Revenue
- Top Products by Quantity Sold
- Frequently Bought Together Products
- Product Recommendation System

---

## 👥 Customer Analysis

Includes:

- Customer KPIs
- Top Customers
- Customer Revenue Distribution
- Customer Search
- Customer Summary Table
- Download Customer Data

---

## ⭐ RFM Analysis

Customer segmentation using:

- Recency
- Frequency
- Monetary

Displays:

- Customer Segments
- High- Value Customers
- Regular Customers
- Occassional Loyalists
- At Risk Customers
- Lost Customers

---

# 📊 Dataset Information

The dataset contains transactional records from a online retail store.

### Features

- Invoice Number
- Stock Code
- Description
- Quantity
- Invoice Date
- Unit Price
- Customer ID
- Country

---

# 🧹 Data Preprocessing

The following preprocessing steps were performed:

- Removed missing Customer IDs
- Removed duplicate records
- Removed cancelled invoices
- Removed negative quantities
- Removed invalid prices
- Converted Invoice Date to datetime format
- Created Revenue column
- Created additional date features:
  - Year
  - Month
  - Weekday
  - Hour

---

# 📈 Exploratory Data Analysis (EDA)

The project includes:

- Monthly Revenue Trend
- Revenue Distribution
- Top Products
- Top Customers
- Country-wise Revenue
- Sales by Hour
- Sales by Weekday

---

# ⭐ RFM Analysis

Customers were segmented using:

- **Recency** – Days since last purchase
- **Frequency** – Number of purchases
- **Monetary** – Total amount spent

Customer segments include:

-  High-value Customers
-  Regular Customers
-  Occassional Customers
-  At Risk
-  Lost Customers

---

# 🤝 Product Recommendation

A simple recommendation system was built using **Frequently Bought Together** analysis.

It identifies products commonly purchased together by analyzing invoice transactions.

Business benefits include:

- Cross-selling
- Product Bundling
- Upselling
- Increasing Average Order Value

---

# 📊 Key Business Insights

- The United Kingdom contributes the highest revenue.
- Revenue is concentrated among a relatively small group of high-value customers.
- Champion customers are valuable candidates for loyalty and retention programs.
- Frequently Bought Together products can be bundled to improve sales.
- Understanding sales trends can support inventory planning and marketing strategies.

---

# 🛠 Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Matplotlib
- Collections
- Itertools

---

# ▶️ How to Run the Project


### 2️⃣ Navigate to the Project



### 3️⃣ Install Dependencies

```In terminal run ->> pip install -r requirements.txt
```

### 4️⃣ Run the Streamlit App

``` In terminal run ->> streamlit run app.py
```

---

# 👨‍💻 Author

**Aman Sarkar**

---

# ⭐ Acknowledgements

This project was developed as part of a **Data Analytics Internship** to demonstrate practical skills in:

- Data Cleaning
- Exploratory Data Analysis
- Customer Analytics
- Business Intelligence
- Streamlit Dashboard Development
- RFM Customer Segmentation

---

