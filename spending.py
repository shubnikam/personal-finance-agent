import pandas as pd
import matplotlib.pyplot as plt

# Load + Clean (same as before)
df = pd.read_csv('dataset.csv', delimiter='\t')
df.columns = df.columns.str.strip().str.lower()

df['date'] = pd.to_datetime(df['date'], errors='coerce', utc=True)
df = df.dropna(subset=['date'])  # drop rows where date couldn't be parsed


# Fix category typos
df['category'] = df['category'].astype(str).str.strip().str.lower()
df['category'] = df['category'].replace({
    'coffe': 'coffee',
    'restuarant': 'restaurant',
    'film/enjoyment': 'entertainment',
    'rent car': 'rentcar'
})
df['category'] = df['category'].str.capitalize()

df['amount'] = pd.to_numeric(df['amount'], errors='coerce')
df = df.dropna().reset_index(drop=True)


# Grouping small categories into 'Other'
category_totals = df.groupby('category')['amount'].sum()
threshold = 0.03 * category_totals.sum()  # categories under 3% of total
category_totals_filtered = category_totals[category_totals >= threshold]
others_total = category_totals[category_totals < threshold].sum()
category_totals_filtered['Other'] = others_total

# Plot cleaned pie chart
plt.figure(figsize=(8, 8))
plt.pie(category_totals_filtered, labels=category_totals_filtered.index, autopct='%1.1f%%', startangle=140)
plt.title('Total Spending by Category (Grouped)')
plt.axis('equal')
plt.tight_layout()
plt.show()

# ----------------------------------------
# 📆 BAR CHART: Monthly Spend Trend
# ----------------------------------------
df['month'] = df['date'].dt.to_period('M')
monthly_totals = df.groupby('month')['amount'].sum()

plt.figure(figsize=(10, 6))
monthly_totals.plot(kind='bar', color='skyblue')
plt.title('Total Spending Per Month')
plt.ylabel('Amount Spent')
plt.xlabel('Month')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
