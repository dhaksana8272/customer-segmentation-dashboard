from sklearn.preprocessing import LabelEncoder

def preprocess_data(df):
    df = df.copy()

    encoder = LabelEncoder()

    if "Gender" in df.columns:
        df["Gender_Encoded"] = encoder.fit_transform(df["Gender"])

    return df