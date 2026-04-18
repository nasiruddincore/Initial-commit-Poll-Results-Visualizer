import pandas as pd

def get_summary(df):
    return df['Product'].value_counts(normalize=True) * 100

def trend_analysis(df):
    trend = df.groupby(['Date', 'Product']).size().unstack().fillna(0)
    return trend

def region_analysis(df):
    return pd.crosstab(df['Region'], df['Product'])