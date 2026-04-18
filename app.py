import streamlit as st
import pandas as pd
import plotly.express as px

from src.data_generator import generate_data
from src.preprocess import load_and_clean, encode
from src.model import train_model
from src.analysis import get_summary, trend_analysis, region_analysis

st.set_page_config(page_title="Poll Results Dashboard", layout="wide")

st.title("📊 Poll Results Visualizer (ML + Trends)")

# Generate or Load Data
if st.button("Generate New Data"):
    generate_data()

df = load_and_clean()
df, le_region, le_age, le_product = encode(df)

# Sidebar Filters
st.sidebar.header("Filters")
region = st.sidebar.selectbox("Region", df['Region'].unique())
age = st.sidebar.selectbox("Age Group", df['Age_Group'].unique())

filtered_df = df[(df['Region'] == region) & (df['Age_Group'] == age)]

# ------------------------
# SUMMARY
# ------------------------
st.subheader("📌 Summary")
summary = get_summary(df)
st.dataframe(summary)

fig = px.pie(values=summary.values, names=summary.index, title="Product Share")
st.plotly_chart(fig)

# ------------------------
# TREND
# ------------------------
st.subheader("📈 Trend Analysis")
trend = trend_analysis(df)

fig_trend = px.line(trend)
st.plotly_chart(fig_trend)

# ------------------------
# REGION ANALYSIS
# ------------------------
st.subheader("🌍 Region Analysis")
region_df = region_analysis(df)

fig_region = px.bar(region_df, barmode='group')
st.plotly_chart(fig_region)

# ------------------------
# ML MODEL
# ------------------------
st.subheader("🤖 ML Prediction")

model, acc = train_model(df)
st.write(f"Model Accuracy: {acc:.2f}")

selected_region = st.selectbox("Select Region", df['Region'].unique())
selected_age = st.selectbox("Select Age Group", df['Age_Group'].unique())

if st.button("Predict Preference"):
    r = le_region.transform([selected_region])[0]
    a = le_age.transform([selected_age])[0]

    pred = model.predict([[r, a]])
    result = le_product.inverse_transform(pred)[0]

    st.success(f"Predicted Product: {result}")

# ------------------------
# INSIGHTS
# ------------------------
st.subheader("📊 Insights")

top_product = df['Product'].value_counts().idxmax()
st.write(f"Most Preferred Product: {top_product}")