# US Accidents Analysis (2016 - 2023)

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Pandas](https://img.shields.io/badge/Data%20Analysis-Pandas-green.svg)
![Seaborn](https://img.shields.io/badge/Visualization-Seaborn-orange.svg)

## 📌 Overview
This project analyzes a massive-scale dataset of traffic accidents in the United States. By processing millions of records, we visualize traffic patterns, weather impacts, and geographical hotspots to understand the primary causes of road accidents.

## 📊 Dataset
- **Source:** [US Accidents (Kaggle)](https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents)
- **Size:** Over 7.7 million records (~3.5 GB)
- **Features:** 46 attributes including GPS coordinates, weather conditions, visibility, and accident severity.



## 🛠️ Key Features
- **Time-Series Analysis:** Identification of peak accident hours (Rush Hour analysis).
- **Geospatial Insights:** Breakdown of accident frequency by State and City.
- **Environmental Impact:** Correlation between weather conditions (Fog, Rain, Snow) and accident severity.
- **Optimized Performance:** Uses sampling techniques and memory-efficient loading to handle "Big Data" on standard hardware.

## 📈 Visualizations Included
1. **Hourly Distribution:** A histogram showing morning and evening peaks.
2. **State Rankings:** A bar chart of the top 10 most accident-prone states.
3. **Weather Analysis:** Frequency of accidents under different weather conditions.
4. **Severity Boxplots:** Analysis of how accident severity impacts traffic distance (road blockage).



## 🚀 How to Run
1. **Requirements:**
   ```bash
   pip install pandas matplotlib seaborn
