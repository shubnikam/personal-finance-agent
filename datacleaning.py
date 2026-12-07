import pandas as pd

# 1. Load dataset with tab separator
df = pd.read_csv('dataset.csv', delimiter='\t')

# 2. Debug: Print column names
print("Columns loaded:", df.columns)

# 3. Normalize column names
df.columns = df.columns.str.strip().str.lower()  # -> date, category, amount

# 4. Convert 'date' column to datetime
df['date'] = pd.to_datetime(df['date'], errors='coerce')

# 5. Fix category typos
# Normalize category labels
df['category'] = df['category'].str.strip().str.lower()

# Normalize category labels (fix typos before anything else)
df['category'] = df['category'].astype(str).str.strip().str.lower()

# Fix known typos or inconsistencies
category_corrections = {
    'coffe': 'coffee',
    'restuarant': 'restaurant',
    'tech ': 'tech',
    'transport ': 'transport',
    'rent car': 'rentcar',
    'film/enjoyment': 'entertainment'
}
df['category'] = df['category'].replace(category_corrections)

# Capitalize final for display
df['category'] = df['category'].str.capitalize()

df['amount'] = pd.to_numeric(df['amount'], errors='coerce')
df = df.dropna().reset_index(drop=True)
df['month'] = df['date'].dt.to_period('M').dt.to_timestamp()

# 6. Convert 'amount' to numeric
df['amount'] = pd.to_numeric(df['amount'], errors='coerce')

# 7. Drop rows with any missing values
df = df.dropna().reset_index(drop=True)

# 8. Final output
print("✅ Cleaned Data Preview:")
print(df.info())
print(df.head())
