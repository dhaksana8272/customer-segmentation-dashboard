def generate_insights(df):

    insights = []

    highest_spenders = df.loc[
        df["Spending Score (1-100)"].idxmax()
    ]

    insights.append(
        f"Highest spending score customer age: {highest_spenders['Age']}"
    )

    insights.append(
        f"Average annual income: {df['Annual Income (k$)'].mean():.2f}"
    )

    insights.append(
        f"Average spending score: {df['Spending Score (1-100)'].mean():.2f}"
    )

    return insights