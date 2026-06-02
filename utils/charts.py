import plotly.express as px
import pandas as pd


def age_distribution(df):

    fig = px.histogram(
        df,
        x="Age",
        nbins=20,
        title="Age Distribution"
    )

    return fig


def income_distribution(df):

    fig = px.histogram(
        df,
        x="Annual Income (k$)",
        title="Income Distribution"
    )

    return fig


def spending_distribution(df):

    fig = px.histogram(
        df,
        x="Spending Score (1-100)",
        title="Spending Score Distribution"
    )

    return fig


def gender_distribution(df):

    gender_counts = df["Gender"].value_counts()

    fig = px.pie(
        values=gender_counts.values,
        names=gender_counts.index,
        title="Gender Distribution"
    )

    return fig


def cluster_plot(df):

    fig = px.scatter(
        df,
        x="Annual Income (k$)",
        y="Spending Score (1-100)",
        color="Cluster",
        title="Customer Segments",
        hover_data=["Age", "Gender"]
    )

    return fig


def elbow_chart(wcss):

    data = pd.DataFrame({
        "Clusters": range(1, 11),
        "WCSS": wcss
    })

    fig = px.line(
        data,
        x="Clusters",
        y="WCSS",
        markers=True,
        title="Elbow Method"
    )

    return fig