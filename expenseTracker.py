import streamlit as st
import pandas as pd
import numpy as np

# App title
st.title("💸 Personal Expense Tracker")

# Load CSV data
@st.cache_data
def load_data(path):
    return pd.read_csv(path)

df = load_data('data/c.csv')

# Get unique payment methods and categories
payment_Method = df['payment_mode'].unique()
categories = df['category'].unique()

# ---- Raw Data Section ----
st.subheader("Raw Data")

# Set index to start from 1 (only for display purposes)
df.index = np.arange(1, len(df) + 1)

# Display raw data
st.dataframe(df)

# ---- Sidebar Filters ----
st.sidebar.title("Filters")

# Multi-select filter for payment modes
payment_type = st.sidebar.multiselect(
    "Payment Modes",
    options=payment_Method,
    default=["Cash", "Online", "Card", "Crypto", "Bank Transfer"]
)

# Multi-select filter for categories
category = st.sidebar.multiselect(
    "Categories",
    options=categories,
    default=list(categories)
)
# ---- Overall Total Expense ----
total = df['amount'].sum()
st.metric("Total Expense", f"Rs {total}")

# ---- Expense Date Wise ----
st.header("Expense Data wise: ")
yearly_expense = st.selectbox("Choose expense By year: ", options=['ALL'] + ['2024', '2025'])

df["date"] = pd.to_datetime(df["date"])
amount = df.groupby("date")["amount"].sum().reset_index()
if yearly_expense == '2024':
    df_2024 = df[df["date"].dt.year == 2024]
    amount = df_2024.groupby("date")["amount"].sum().reset_index()
elif yearly_expense == '2025':
    df_2025 = df[df['date'].dt.year == 2025]
    amount = df_2025.groupby("date")["amount"].sum().reset_index()

amount.index = np.arange(1, len(amount) + 1)
st.dataframe(amount)
st.scatter_chart(amount, x="date", y='amount', height=400)

# ---- Expense Column Wise ----

category_type, payment = st.columns(2)

with category_type:
    st.header("Category:")

    # ---- Total Expense by Category ----
    st.subheader("Total Expense by Category:")

    # Filter data by selected categories and calculate total amount
    category_totals = (
        df[df["category"].isin(category)]
        .groupby("category")["amount"]
        .sum()
        .reset_index()
    )

    # Reset index to start from 1 for display
    category_totals.index = np.arange(1, len(category_totals) + 1)

    st.dataframe(category_totals)
    st.bar_chart(category_totals, x='category', y='amount', height=400)

with payment:
    st.header("Payment:")
    # ---- Total Expense by Payment Mode ----
    st.subheader("Total Expense by Payment Mode:")

    # Filter data by selected payment modes and calculate total amount
    payment_Method_totals = (
        df[df["payment_mode"].isin(payment_type)]
        .groupby("payment_mode")["amount"]
        .sum()
        .reset_index()
    )

    # Reset index to start from 1 for display
    payment_Method_totals.index = np.arange(1, len(payment_Method_totals) + 1)

    st.dataframe(payment_Method_totals)
    
    # ---- Bar Chart Visualization ----
    st.bar_chart(payment_Method_totals, x='payment_mode', y='amount', height=400)