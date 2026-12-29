import pandas as pd
import numpy as np
from pathlib import Path

# 1. Load the dataset
file_path = Path(__file__).resolve().parent.parent / "data" / "weather_data.csv"
data = pd.read_csv(file_path)

print("Original dataset shape:", data.shape)

# 2. Convert date column into datetime format
data["date"] = pd.to_datetime(data["date"], errors="coerce")

# 3. Remove duplicate records
data = data.drop_duplicates()

# 4. Remove records with missing date or city
data = data.dropna(subset=["date", "city"])

# 5. Select numerical weather columns
numeric_columns = [
    "temperature_2m_max",
    "temperature_2m_min",
    "temperature_2m_mean",
    "precipitation_sum",
    "relative_humidity_2m_mean",
    "wind_speed_10m_max"
]

# Keep only columns available in the dataset
numeric_columns = [
    col for col in numeric_columns if col in data.columns
]

# 6. Convert numerical columns into numeric format
for col in numeric_columns:
    data[col] = pd.to_numeric(data[col], errors="coerce")

# 7. Handle invalid weather values
for col in numeric_columns:
    if "temperature" in col:
        data.loc[~data[col].between(-60, 60), col] = np.nan

    elif "humidity" in col:
        data.loc[~data[col].between(0, 100), col] = np.nan

    elif "precipitation" in col or "wind_speed" in col:
        data.loc[data[col] < 0, col] = np.nan

# 8. Fill missing numerical values using city-wise median
for col in numeric_columns:
    data[col] = data[col].fillna(
        data.groupby("city")[col].transform("median")
    )

    # Fill any remaining missing values with overall median
    if data[col].notna().any():
        data[col] = data[col].fillna(data[col].median())

# 9. Check remaining missing values
print("\nMissing values after cleaning:")
print(data.isnull().sum())

# 10. Save cleaned dataset
output_path = file_path.parent / "weather_data_cleaned.csv"
data.to_csv(output_path, index=False)

print("\nCleaned dataset shape:", data.shape)
print("Cleaned dataset saved successfully!")