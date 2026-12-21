import os
from database import initialize_database, save_transactions, load_transactions
import plotly.express as px
from analyzer import categorize, detect_subscriptions, detect_anomalies
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="FinanceIQ",
    page_icon="💰",
    layout="wide"
)

demo_mode = os.getenv("DEMO_MODE", "false") == "true"

if not demo_mode:
    initialize_database()

st.title("FinanceIQ")
st.subheader("Personal Financial Analytics")

st.caption(
    "Analyze spending, identify recurring payments, "
    "and discover unusual financial transactions."
)

uploaded_file = st.file_uploader(
    "Upload your financial transactions",
    type=["csv"]
)

if uploaded_file is not None:
    transactions = pd.read_csv(uploaded_file)
else:
    transactions = pd.read_csv("transactions.csv")

required_columns = ["date", "merchant", "amount"]

for column in required_columns:
    if column not in transactions.columns:
        st.error(f"Missing required column: {column}")
        st.stop()

transactions["amount"] = pd.to_numeric(
    transactions["amount"], errors="coerce"
)

transactions["date"] = pd.to_datetime(
    transactions["date"], errors="coerce"
)

if transactions[required_columns].isna().any().any():
    st.error("Your CSV contains invalid or missing values.")
    st.stop()

transactions["category"] = transactions["merchant"].apply(categorize)

all_transactions = transactions.copy()

st.sidebar.header("Filters")

selected_categories = st.sidebar.multiselect(
    "Select Categories",
    transactions["category"].unique(),
    default=transactions["category"].unique()
)

transactions = transactions[
    transactions["category"].isin(selected_categories)
]

if transactions.empty:
    st.warning("No transactions to display.")
    st.stop()

total = transactions["amount"].sum()
average = transactions["amount"].mean()
largest = transactions["amount"].max()

col1, col2, col3 = st.columns(3)

col1.metric("Total Spending", f"${total:.2f}")
col2.metric("Average Spending", f"${average:.2f}")
col3.metric("Largest Purchase", f"${largest:.2f}")

st.subheader("Transaction History")
st.dataframe(transactions)

st.subheader("Spending by Category")

category_totals = transactions.groupby("category")["amount"].sum().reset_index()

fig = px.pie(
    category_totals,
    names="category",
    values="amount",
    hole=0.4
)

st.plotly_chart(fig)

st.subheader("Monthly Spending Trends")

transactions["month"] = transactions["date"].dt.strftime("%Y-%m")

monthly_totals = transactions.groupby("month")["amount"].sum().reset_index()

fig = px.bar(
    monthly_totals,
    x="month",
    y="amount",
    labels={
        "month": "Month",
        "amount": "Total Spending ($)"
    }
)

st.plotly_chart(fig)

st.subheader("Potential Subscriptions")

subscriptions = detect_subscriptions(all_transactions)

if subscriptions:
    subscription_df = pd.DataFrame(subscriptions)

    st.dataframe(subscription_df)

    monthly_cost = subscription_df["Monthly Cost"].sum()

    st.metric("Estimated Monthly Cost", f"${monthly_cost:.2f}")

    st.metric("Estimated Annual Cost", f"${monthly_cost * 12:.2f}")

else:
    st.info("No potential subscriptions detected.")

st.subheader("Unusual Transactions")

anomalies = detect_anomalies(all_transactions)

if anomalies.empty:
    st.success("No unusual transactions detected.")
else:
    st.warning(f"{len(anomalies)} unusual transaction(s) detected.")
    st.dataframe(anomalies)

if not demo_mode:
    st.subheader("Transaction Database")

    if st.button("Save Transactions"):
        if uploaded_file is not None:
            save_transactions(all_transactions)
            st.success("Transactions saved successfully!")
        else:
            st.warning("Upload a CSV file before saving.")

    if st.button("View Saved Transactions"):
        saved = load_transactions()
        st.dataframe(saved)
else:
    st.info("Public demo: permanent storage is disabled.")