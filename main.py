# Weather Data Analyzer
# This program uses NumPy to analyze 30 days of weather data
# from a CSV file: average temperature, hottest and coldest
# day, hot days, and the average of every week.

import numpy as np


def main():
    # Load the CSV file. usecols means: only take column 1
    # (temperature) and column 2 (humidity). Column 0 is the day.
    # skiprows=1 means: skip the first line, it has the headings.
    data = np.loadtxt("weather.csv", delimiter=",", skiprows=1, usecols=(1, 2))

    # data has 30 rows and 2 columns.
    # [:, 0] means: all rows, first column -> temperatures
    # [:, 1] means: all rows, second column -> humidity
    temperatures = data[:, 0]
    humidity = data[:, 1]

    print("Weather Data Analyzer (30 days)")
    print("-------------------------------")

    print("Average temperature :", round(np.mean(temperatures), 1), "C")
    print("Average humidity    :", round(np.mean(humidity), 1), "%")

    # np.argmax gives the position (index) of the biggest value.
    # Index starts from 0, so day number = index + 1
    hottest_day = np.argmax(temperatures) + 1
    coldest_day = np.argmin(temperatures) + 1

    print("Hottest day         : Day", hottest_day, "-", np.max(temperatures), "C")
    print("Coldest day         : Day", coldest_day, "-", np.min(temperatures), "C")

    # Standard deviation tells us how much the temperature
    # changes from day to day. Small value = steady weather.
    print("Temperature change  :", round(np.std(temperatures), 1), "(standard deviation)")

    # temperatures > 35 gives True/False for every day.
    # np.sum counts how many times True came.
    hot_days = np.sum(temperatures > 35)
    very_hot_days = np.sum(temperatures >= 40)

    print("Hot days (above 35C):", hot_days)
    print("Very hot days (40C+):", very_hot_days)

    # Take the first 28 days and reshape them into 4 weeks of 7 days.
    # Then axis=1 means: calculate the average of every row (week).
    first_28_days = temperatures[:28]
    weeks = first_28_days.reshape(4, 7)
    weekly_averages = np.mean(weeks, axis=1)

    print("")
    print("Weekly average temperature:")
    week_number = 1
    for average in weekly_averages:
        print("- Week", week_number, ":", round(average, 1), "C")
        week_number = week_number + 1


main()
