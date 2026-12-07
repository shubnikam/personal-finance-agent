import pandas as pd
from prophet import Prophet
import matplotlib.pyplot as plt

# Load cleaned data
df = pd.read_csv('dataset.csv', delimiter='\t')
df.columns = df.columns.str.strip().str.lower()
df['date'] = pd.to_datetime(df['date'], errors='coerce')
df['amount'] = pd.to_numeric(df['amount'], errors='coerce')
df = df.dropna().reset_index(drop=True)

# Group by month for forecasting
df['month'] = df['date'].dt.to_period('M').dt.to_timestamp()
monthly_spend = df.groupby('month')['amount'].sum().reset_index()
monthly_spend.columns = ['ds', 'y']  # Prophet needs these names

# Build and fit Prophet model
model = Prophet()
model.fit(monthly_spend)

# Future 6 months
future = model.make_future_dataframe(periods=6, freq='M')
forecast = model.predict(future)

# Plot
fig = model.plot(forecast)
plt.title("Forecasted Monthly Spending")
plt.xlabel("Month")
plt.ylabel("Amount Spent")
plt.tight_layout()
plt.show()
