
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import calendar

# Project folder paths
project_path = Path(__file__).resolve().parent.parent
data_path = project_path / "data" / "weather_data_cleaned.csv"
output_path = project_path / "outputs"

# Create outputs folder if it does not exist
output_path.mkdir(exist_ok=True)

# Load cleaned dataset
data = pd.read_csv(data_path)
data["date"] = pd.to_datetime(data["date"])

sns.set_theme(style="whitegrid")

# --------------------------------
# Chart 1: Average Temperature by City
# --------------------------------
city_temp = (
    data.groupby("city")["temperature_2m_mean"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 6))
sns.barplot(x=city_temp.index, y=city_temp.values)
plt.title("Top 10 Cities by Average Temperature")
plt.xlabel("City")
plt.ylabel("Average Temperature (°C)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(output_path / "average_temperature_by_city.png")
plt.close()

# --------------------------------
# Chart 2: Monthly Average Temperature
# --------------------------------
data["month"] = data["date"].dt.month

monthly_temp = data.groupby("month")[
    "temperature_2m_mean"
].mean()

monthly_temp = monthly_temp.reindex(range(1, 13))

plt.figure(figsize=(10, 5))
plt.plot(
    monthly_temp.index,
    monthly_temp.values,
    marker="o"
)
plt.title("Monthly Average Temperature")
plt.xlabel("Month")
plt.ylabel("Average Temperature (°C)")
plt.xticks(
    range(1, 13),
    [calendar.month_name[m] for m in range(1, 13)],
    rotation=45
)
plt.tight_layout()
plt.savefig(output_path / "monthly_average_temperature.png")
plt.close()

# --------------------------------
# Chart 3: Average Humidity by City
# --------------------------------
city_humidity = (
    data.groupby("city")["relative_humidity_2m_mean"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 6))
sns.barplot(x=city_humidity.index, y=city_humidity.values)
plt.title("Top 10 Cities by Average Humidity")
plt.xlabel("City")
plt.ylabel("Average Humidity (%)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(output_path / "average_humidity_by_city.png")
plt.close()

# --------------------------------
# Chart 4: Total Rainfall by City
# --------------------------------
city_rainfall = (
    data.groupby("city")["precipitation_sum"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 6))
sns.barplot(x=city_rainfall.index, y=city_rainfall.values)
plt.title("Top 10 Cities by Total Rainfall")
plt.xlabel("City")
plt.ylabel("Total Rainfall (mm)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(output_path / "total_rainfall_by_city.png")
plt.close()

print("All visualizations created successfully!")
print("Charts are saved in the outputs folder.")
