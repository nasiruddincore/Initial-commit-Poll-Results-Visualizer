import pandas as pd
from sklearn.preprocessing import LabelEncoder

def load_and_clean():
    df = pd.read_csv("data/poll_data.csv")
    df.dropna(inplace=True)
    df['Date'] = pd.to_datetime(df['Date'])
    return df

def encode(df):
    le_region = LabelEncoder()
    le_age = LabelEncoder()
    le_product = LabelEncoder()

    df['Region_enc'] = le_region.fit_transform(df['Region'])
    df['Age_enc'] = le_age.fit_transform(df['Age_Group'])
    df['Product_enc'] = le_product.fit_transform(df['Product'])

    return df, le_region, le_age, le_product