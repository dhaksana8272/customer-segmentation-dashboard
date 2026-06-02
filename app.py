import streamlit as st

from utils.data_loader import load_data
from utils.preprocessing import preprocess_data
from utils.clustering import (
    calculate_elbow,
    perform_clustering
)
from utils.insights import generate_insights
from utils.charts import *

st.set_page_config(
    page_title="Customer Segmentation Dashboard",
    layout="wide"
)

st.title("🛍 Customer Segmentation Dashboard")

df = load_data()

df = preprocess_data(df)

st.sidebar.header("Settings")

n_clusters = st.sidebar.slider(
    "Select Number of Clusters",
    2,
    10,
    5
)

st.subheader("Dataset Preview")

st.dataframe(df.head())

# KPIs

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Customers",
    len(df)
)

col2.metric(
    "Average Income",
    round(df["Annual Income (k$)"].mean(), 2)
)

col3.metric(
    "Average Spending",
    round(df["Spending Score (1-100)"].mean(), 2)
)

st.divider()

st.subheader("Customer Analysis")

col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(
        age_distribution(df),
        use_container_width=True
    )

with col2:
    st.plotly_chart(
        gender_distribution(df),
        use_container_width=True
    )

col3, col4 = st.columns(2)

with col3:
    st.plotly_chart(
        income_distribution(df),
        use_container_width=True
    )

with col4:
    st.plotly_chart(
        spending_distribution(df),
        use_container_width=True
    )

st.divider()

X = df[
    [
        "Annual Income (k$)",
        "Spending Score (1-100)"
    ]
]

wcss = calculate_elbow(X)

st.subheader("Elbow Method")

st.plotly_chart(
    elbow_chart(wcss),
    use_container_width=True
)

clusters, model = perform_clustering(
    X,
    n_clusters=n_clusters
)

df["Cluster"] = clusters.astype(str)

st.subheader("Customer Segments")

st.plotly_chart(
    cluster_plot(df),
    use_container_width=True
)

st.subheader("Cluster Summary")

summary = df.groupby("Cluster")[
    [
        "Age",
        "Annual Income (k$)",
        "Spending Score (1-100)"
    ]
].mean()

st.dataframe(summary)

st.subheader("Business Insights")

insights = generate_insights(df)

for insight in insights:
    st.success(insight)