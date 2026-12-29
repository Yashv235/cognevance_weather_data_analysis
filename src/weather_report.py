
import pandas as pd
from pathlib import Path
import calendar

# Set project paths
project_path = Path(__file__).resolve().parent.parent
data_path = project_path / "data" / "weather_data_cleaned.csv"
output_path = project_path / "outputs"

output_path.mkdir(exist_ok=True)

# Load cleaned dataset
data = pd.read_csv(data_path)
data["date"] = pd.to_datetime(data["date"])

# Calculate city-wise statistics
city_stats = data.groupby("city").agg(
    average_temperature=("temperature_2m_mean", "mean"),
    average_humidity=("relative_humidity_2m_mean", "mean"),
    total_rainfall=("precipitation_sum", "sum")
)

# Find important results
warmest_city = city_stats["average_temperature"].idxmax()
coolest_city = city_stats["average_temperature"].idxmin()
most_humid_city = city_stats["average_humidity"].idxmax()
highest_rainfall_city = city_stats["total_rainfall"].idxmax()

warmest_temp = city_stats.loc[warmest_city, "average_temperature"]
coolest_temp = city_stats.loc[coolest_city, "average_temperature"]
highest_humidity = city_stats.loc[most_humid_city, "average_humidity"]
highest_rainfall = city_stats.loc[highest_rainfall_city, "total_rainfall"]

# Monthly temperature analysis
data["month"] = data["date"].dt.month
monthly_temp = data.groupby("month")["temperature_2m_mean"].mean()

hottest_month = calendar.month_name[monthly_temp.idxmax()]
coldest_month = calendar.month_name[monthly_temp.idxmin()]

# Create report
report = f"""
========================================
       WEATHER DATA ANALYSIS REPORT
========================================

1. PROJECT OVERVIEW

This project analyzes weather data using Python.
Pandas is used for data processing and analysis,
while Matplotlib and Seaborn are used for
data visualization.

2. DATASET INFORMATION

Total records: {len(data)}
Total cities: {data['city'].nunique()}
Start date: {data['date'].min().date()}
End date: {data['date'].max().date()}

3. KEY FINDINGS

Warmest city by average temperature:
{warmest_city} ({warmest_temp:.2f} °C)

Coolest city by average temperature:
{coolest_city} ({coolest_temp:.2f} °C)

City with highest average humidity:
{most_humid_city} ({highest_humidity:.2f} %)

City with highest recorded total rainfall:
{highest_rainfall_city} ({highest_rainfall:.2f} mm)

Hottest calendar month by average temperature:
{hottest_month}

Coldest calendar month by average temperature:
{coldest_month}

4. VISUALIZATION

The project generated the following charts:

- Average temperature by city
- Monthly average temperature
- Average humidity by city
- Total rainfall by city

5. TOOLS AND TECHNOLOGIES

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

6. CONCLUSION

The analysis helped identify temperature,
humidity, and rainfall patterns across cities
and months. Data visualization made it easier
to understand weather variations and compare
weather conditions.

========================================
             END OF REPORT
========================================
"""

# Save report
report_file = output_path / "weather_analysis_report.txt"
report_file.write_text(report, encoding="utf-8")

print(report)
print("\nReport generated successfully!")
print("Saved at:", report_file)
