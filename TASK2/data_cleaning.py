import pandas as pd

# Load Dataset
df = pd.read_csv("Global_Superstore2.csv", encoding="latin1")

# Display first 5 rows
print("First 5 Rows:")
print(df.head())

# Dataset Information
print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)

# Check Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Handle Missing Values
df = df.dropna()

# Check Duplicate Rows
print("\nDuplicate Rows:", df.duplicated().sum())

# Remove Duplicates
df = df.drop_duplicates()

# Convert Date Columns
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

# Verify Data Types
print("\nUpdated Data Types:")
print(df.dtypes)

# Export Cleaned Dataset
df.to_csv("Global_Superstore_Cleaned.csv", index=False)

print("\nData Cleaning Completed Successfully!")
print("Cleaned file saved as Global_Superstore_Cleaned.csv")