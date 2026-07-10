import math
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime

#Opening Data File
file = open("Data.txt", "r")
data = file.readlines()

#Temperatures For Each Day
data_array = np.zeros((253, 365))

#Dates Of Every Year
day_array = np.zeros((253, 365)).astype(str)

#Annual Average Temperatures (Average = 0, Standard Deviation = 1)
Annual_summary_array = np.zeros((252, 2))

#Average Temperature For Each Date (Average = 0, Standard Deviation = 1)
Daily_summary_array = np.zeros((365, 2))

#Storing Daily Percentiles and CI (Temperature = 0, Lower CI = 1, Percentile = 2, Upper CI = 3, Date = 4)
Percentile_array = [[]]

#List Of Dates
Day_array = []

#List Of Temperature Bins
Temps = np.linspace(-14, 30, 441)

#Temperature Percentiles
Temp_iles = []
Temp_iles_2 = [[]]

#Averaging Period
Data_start = 1772
Average_start = 1972
Average_end = 2022

#Other Stuff
year_count = 0
count = 0
summate = 0
sumsq = 0
z_s = 1.96

#Creation Of Data Array and Annual Summary Array
for line in data:
    data_array[year_count][count] = float(line[12:len(line)-1])
    day_array[year_count][count] = line[0:10]
    count += 1

    if count == 365:

        for i in range(0, 365):
            summate += data_array[year_count][i]

        average = summate / 365

        for i in range(0, 365):
            sumsq += (data_array[year_count][i] - average) ** 2

        sd = np.sqrt(sumsq / 365)
        Annual_summary_array[year_count][0] = average
        Annual_summary_array[year_count][1] = sd

        summate = 0
        sumsq = 0
        year_count += 1
        count = 0

#Creation Of Daily Summary Array
for i in range(0, 365):
    summate = 0
    sumsq = 0
    for j in range(0, Average_end - Average_start + 1):
        summate += data_array[Average_start - Data_start + j][i]
    average = summate / (Average_end - Average_start + 1)
    Daily_summary_array[i][0] = average

    for j in range(0, Average_end - Average_start + 1):
        sumsq += (data_array[Average_start - Data_start + j][i] - average)**2
    sd = np.sqrt(sumsq/(Average_end - Average_start + 1))
    Daily_summary_array[i][1] = sd

#Creation Of Percentile Array
for i in range(0, 252):
    for j in range(0, 365):
        z = (data_array[i][j] - Daily_summary_array[j][0])/(Daily_summary_array[j][1])
        z_L = z - z_s * (Daily_summary_array[j][1] / np.sqrt(Average_end - Average_start + 1))
        z_U = z + z_s * (Daily_summary_array[j][1] / np.sqrt(Average_end - Average_start + 1))
        percentile = 50 + 50 * math.erf(z / np.sqrt(2))
        lower_CI = 50 + 50 * math.erf(z_L / np.sqrt(2))
        upper_CI = 50 + 50 * math.erf(z_U / np.sqrt(2))
        Percentile_array.append([data_array[i][j] ,lower_CI, percentile, upper_CI, day_array[i][j]])

for j in range(0, 365):
    Temp_iles.append(day_array[251][j])
    for i in Temps:
        z = (i - Daily_summary_array[j][0]) / (Daily_summary_array[j][1])
        percentile = 50 + 50 * math.erf(z / np.sqrt(2))
        if percentile >= 99.99995 or percentile <= 0.00005:
            percentile = "-"
        elif percentile >= 99.99905 or percentile <= 0.00095:
            percentile = round(percentile, 4)
        elif percentile >= 99.9905 or percentile <= 0.0095:
            percentile = round(percentile, 3)
        elif percentile >= 99.905 or percentile <= 0.095:
            percentile = round(percentile, 2)
        elif percentile >= 99.05 or percentile <= 0.95:
            percentile = round(percentile, 1)
        else:
            percentile = round(percentile, 0)
        Temp_iles.append(percentile)
    Temp_iles_2.append(Temp_iles)
    Temp_iles = []

Date = input("Input date in the form DD/MM: ")
Temperature = float(input("Input CET: "))

Year, Month, Day = 2023, int(Date[3:5]), int(Date[0:2])
Day_of_year = int(round(datetime(Year, Month, Day).timetuple().tm_yday))

Num = int(round((Temperature + 14) * 10))

print("Percentile: ", Temp_iles_2[Day_of_year][Num+1])