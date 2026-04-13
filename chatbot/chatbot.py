def chatbot(query, df):
    query = query.lower()

    if "revenue" in query:
        return f"Average revenue is {df['revenue'].mean()}"

    elif "top department" in query:
        top = df.loc[df['revenue'].idxmax()]
        return f"Top department is {top['department']}"

    else:
        return "Query not understood"