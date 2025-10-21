# AQI analyzer

A simple Python program that fetches hourly AQI data for most major pollutants from the Open Meteo API and then displays the worst and the best hours of the day in terms of air quality

# Features

- pulls hourly AQI data for major pollutants from Open Meteo API for a given coordinate
- finds the pollutant with the highest sub-index for each hour
- maps each day in a 4 day range to the hours with the lowest and the highest AQIs and the defining pollutants
- saves the results in a simple .txt file 


# How to run

- clone this repository git clone https://github.com/mainzain/best-AQI-hour-finder.git
- cd best-AQI-hour-finder
- run python3 aqi_analyzer.py

# API used

Open Meteo API (https://open-meteo.com/en/docs)