import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------
# STEP 1: CREATE SYNTHETIC DATA
# -------------------------------
np.random.seed(42)

n = 300
data = pd.DataFrame({
    "Respondent_ID": range(1, n+1),
    "Region": np.random.choice(["North", "South", "East", "West"], n),
    "Age_Group": np.random.choice(["18-25", "26-35", "36-50"], n),
    "Product": np.random.choice(["Product A", "Product B", "Product C"], n),
    "Date": pd.date_range(start="2024-01-01", periods=n, freq='D')
})

# Save dataset
data.to_csv("data/poll_data.csv", index=False)

# -------------------------------
# STEP 2: LOAD DATA
# -------------------------------
df = pd.read_csv("data/poll_data.csv")

# -------------------------------
# STEP 3: CLEAN DATA
# -------------------------------
df.dropna(inplace=True)

# -------------------------------
# STEP 4: ANALYSIS
# -------------------------------
vote_counts = df["Product"].value_counts()
percentages = df["Product"].value_counts(normalize=True) * 100

summary = pd.DataFrame({
    "Votes": vote_counts,
    "Percentage": percentages.round(2)
})

print("\nSummary:\n", summary)

# -------------------------------
# STEP 5: VISUALIZATION
# -------------------------------

# Bar Chart
plt.figure()
sns.countplot(data=df, x="Product")
plt.title("Product Preference Count")
plt.savefig("outputs/bar_chart.png")

# Pie Chart
plt.figure()
vote_counts.plot.pie(autopct='%1.1f%%')
plt.title("Product Share")
plt.savefig("outputs/pie_chart.png")

# Region-wise Chart
plt.figure()
sns.countplot(data=df, x="Region", hue="Product")
plt.title("Region-wise Preference")
plt.savefig("outputs/region_chart.png")

# -------------------------------
# STEP 6: INSIGHTS
# -------------------------------
top_product = vote_counts.idxmax()
print(f"\nMost Preferred Product: {top_product}")

# -------------------------------
# TREND ANALYSIS
# -------------------------------
df['Date'] = pd.to_datetime(df['Date'])

trend_data = df.groupby(['Date', 'Product']).size().unstack().fillna(0)

trend_data.plot(figsize=(10,5))
plt.title("Trend of Product Preferences Over Time")
plt.xlabel("Date")
plt.ylabel("Votes")
plt.savefig("outputs/trend_chart.png")