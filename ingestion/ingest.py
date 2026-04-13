import pandas as pd

def load_data():
    df = pd.read_csv('../data/sample_data.csv')
    print("Data Ingested Successfully")
    return df

if __name__ == "__main__":
    load_data()