
import pandas as pd
from pathlib import Path

# Load cleaned weather dataset
file_path = Path(__file__).resolve().parent.parent / "data" / "weather_data_cleaned.csv"
data = pd.read_csv(file_path)

# Convert date column
data["date"] = pd.to_datetime(data["date"])

print("===================================")
print("       WEATHER DATA ANALYSIS")
print("===================================")

# 1. Basic dataset information
print("\n1. DATASET INFORMATION")
print("Total records:", len(data))
print("Total cities:", data["city"].nunique())
print("Date range:", data["date"].min(), "to", data["date"].max())

# 2. Average temperature
print("\n2. AVERAGE TEMPERATURE BY CITY")
temperature = data.groupby("city")["temperature_2m_mean"].mean()
print(temperature.sort_values(ascending=False).round(2))

# 3. Maximum temperature
print("\n3. MAXIMUM TEMPERATURE BY CITY")
maximum_temp = data.groupby("city")["temperature_2m_max"].max()
print(maximum_temp.sort_values(ascending=False).round(2))

# 4. Minimum temperature
print("\n4. MINIMUM TEMPERATURE BY CITY")
minimum_temp = data.groupby("city")["temperature_2m_min"].min()
print(minimum_temp.sort_values().round(2))

# 5. Average humidity
print("\n5. AVERAGE HUMIDITY BY CITY")
humidity = data.groupby("city")["relative_humidity_2m_mean"].mean()
print(humidity.sort_values(ascending=False).round(2))

# 6. Total rainfall by city
print("\n6. TOTAL RAINFALL BY CITY")
rainfall = data.groupby("city")["precipitation_sum"].sum()
print(rainfall.sort_values(ascending=False).round(2))

# 7. Overall weather statistics
print("\n7. OVERALL WEATHER STATISTICS")
print(data[[
    "temperature_2m_mean",
    "relative_humidity_2m_mean",
    "precipitation_sum"
]].describe().round(2))

# 8. Monthly temperature analysis
data["month"] = data["date"].dt.month

monthly_temperature = data.groupby("month")[
    "temperature_2m_mean"
].mean()

print("\n8. MONTHLY AVERAGE TEMPERATURE")
print(monthly_temperature.round(2))

# 9. Save city-wise analysis
city_analysis = data.groupby("city").agg(
    average_temperature=("temperature_2m_mean", "mean"),
    maximum_temperature=("temperature_2m_max", "max"),
    minimum_temperature=("temperature_2m_min", "min"),
    average_humidity=("relative_humidity_2m_mean", "mean"),
    total_rainfall=("precipitation_sum", "sum")
).round(2)

output_path = file_path.parent / "city_weather_summary.csv"
city_analysis.to_csv(output_path)

print("\nEDA completed successfully!")
print("City analysis saved to:", output_path)
