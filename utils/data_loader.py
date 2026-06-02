import pandas as pd

def load_data(path="data/Mall_Customers.csv"):
    return pd.read_csv(path)