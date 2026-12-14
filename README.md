# Weather Data Analyzer

A small Python project that uses **NumPy** to analyze 30 days of
weather data. This project in my journey of learning
Python and moving towards AI / Machine Learning.

## What it does

- Loads temperature and humidity data from `weather.csv` using NumPy
- Calculates the average temperature and humidity
- Finds the hottest and coldest day
- Calculates standard deviation (how much the temperature changes)
- Counts hot days (above 35C) and very hot days (40C and above)
- Reshapes the data into weeks and shows every week's average

## What I learned

- What a NumPy array is and why it is faster than a normal list
- Loading a CSV file with `np.loadtxt`
- `np.mean`, `np.max`, `np.min` and `np.std`
- `np.argmax` and `np.argmin` to find the position of a value
- Counting values with a condition, like `temperatures > 35`
- `reshape` to turn 28 days into 4 weeks of 7 days

## How to run

1. Open this folder in VS Code.
2. Open the terminal in VS Code.
3. Install NumPy (only needed the first time):

```
pip install numpy
```

4. Run the program:

```
python main.py
```

If `python` does not work on your computer, use `py` instead:

```
py -m pip install numpy
py main.py
```

## Sample output

```
Weather Data Analyzer (30 days)
-------------------------------
Average temperature : 37.6 C
Average humidity    : 42.5 %
Hottest day         : Day 20 - 44.0 C
Coldest day         : Day 14 - 33.0 C
Temperature change  : 2.9 (standard deviation)
Hot days (above 35C): 21
Very hot days (40C+): 8

Weekly average temperature:
- Week 1 : 37.9 C
- Week 2 : 36.1 C
- Week 3 : 39.6 C
- Week 4 : 37.1 C
```

## Project structure

```
weather-data-analyzer/
|-- main.py           # main program
|-- weather.csv       # 30 days of sample weather data
|-- requirements.txt  # libraries needed
|-- README.md
```
