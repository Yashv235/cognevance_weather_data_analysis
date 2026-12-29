
# Weather Data Analysis using Python

## 1. Project Overview
This project analyzes weather data across different cities using Python. It explores temperature, humidity, and rainfall patterns to identify weather trends and variations.

## 2. Project Objectives
- Collect and analyze weather data.
- Clean missing and incorrect records.
- Analyze temperature variations across cities.
- Study humidity and rainfall patterns.
- Compare average temperatures across months.
- Generate visualizations and a project report.

## 3. Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- VS Code


## 4. Project Structure

```text
cognevance_weather_data_analysis/
├── data/
│   ├── weather_data.csv
│   ├── weather_data_cleaned.csv
│   └── city_weather_summary.csv
│
├── outputs/
│   ├── average_temperature_by_city.png
│   ├── monthly_average_temperature.png
│   ├── average_humidity_by_city.png
│   ├── total_rainfall_by_city.png
│   └── weather_analysis_report.txt
│
├── src/
│   ├── weather_analysis.py
│   ├── weather_eda.py
│   ├── weather_visualization.py
│   └── weather_report.py
│
├── README.md
├── requirements.txt
└── .gitignore
```


## 5. Project Workflow
1. Dataset collection
2. Data loading using Pandas
3. Data cleaning and preprocessing
4. Exploratory Data Analysis (EDA)
5. Weather data visualization
6. Weather insights and report generation

## 6. Key Analysis
- Average temperature by city
- Maximum and minimum temperature
- Average humidity by city
- Total rainfall by city
- Monthly average temperature

## 7. Project Outputs
The project generates four visualization charts and a weather analysis report. All generated files are available in the outputs folder.

## 8. How to Run the Project

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Python files one by one:

```bash
python src/weather_analysis.py
python src/weather_eda.py
python src/weather_visualization.py
python src/weather_report.py
```

## 9. Conclusion
This project demonstrates how Python can be used for weather data cleaning, exploratory analysis, visualization, and reporting. It helps identify weather patterns and compare conditions across different cities and months.

## 10. Internship
Project completed as part of the Data Analysis with Python internship at Cognevance Technologies.
