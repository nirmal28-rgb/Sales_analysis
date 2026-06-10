import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv('data/Sample - Superstore.csv', encoding='latin1')

# Display first rows
print(df.head())

# Dataset information
print(df.info())

# Missing values
print(df.isnull().sum())

# Remove duplicates
df.drop_duplicates(inplace=True)

# Convert Order Date
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Create Month-Year column
df['Month_Year'] = df['Order Date'].dt.to_period('M')

# ---------------- KPIs ----------------

print("Total Sales:", df['Sales'].sum())
print("Total Profit:", df['Profit'].sum())

# ---------------- VISUALS ----------------

# Sales by Region
plt.figure(figsize=(8,5))

sns.barplot(
    x=df.groupby('Region')['Sales'].sum().index,
    y=df.groupby('Region')['Sales'].sum().values
)

plt.title('Sales by Region')

plt.show()

# Top 10 Products
top_products = df.groupby('Sub-Category')['Sales'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,5))

sns.barplot(
    x=top_products.values,
    y=top_products.index
)

plt.title('Top 10 Product Categories')

plt.show()

# Monthly Sales Trend
monthly_sales = df.groupby('Month_Year')['Sales'].sum()

plt.figure(figsize=(14,5))

sns.lineplot(
    x=monthly_sales.index.astype(str),
    y=monthly_sales.values
)

plt.xticks(rotation=90)

plt.title('Monthly Sales Trend')

plt.show()

# Save cleaned dataset
df.to_csv('data/superstore_cleaned.csv', index=False)

print("Cleaned dataset saved successfully!")