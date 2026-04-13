def generate_insights(df):
    top_revenue = df.loc[df['revenue'].idxmax()]
    avg_revenue = df['revenue'].mean()

    insights = {
        "top_revenue_department": top_revenue['department'],
        "top_revenue_value": top_revenue['revenue'],
        "average_revenue": avg_revenue
    }

    return insights