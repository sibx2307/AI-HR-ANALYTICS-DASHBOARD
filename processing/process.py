import pandas as pd

def process_data(df):
    df['revenue_per_order'] = df['revenue'] / df['orders']
    df['date'] = pd.to_datetime(df['date'])
    return df