# Used Car Price Analysis

### Python Data Analysis, Visualization and an Interactive Dashboard

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458)
![Seaborn](https://img.shields.io/badge/Seaborn-Visualization-4c72b0)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-ff4b4b)

**Devixo Solutions AI/ML Internship Program | Task 01**
**Author:** Bilal

---

## Project Objective

Run a complete data analysis workflow on a real-world used cars dataset: loading, cleaning, exploratory data analysis (EDA), statistical analysis, visualization and insight generation.

The main question: **what drives the price of a used car?**

## Dataset

| | |
| --- | --- |
| **Name** | Used Cars Dataset (Craigslist Cars & Trucks) |
| **Source** | [Kaggle](https://www.kaggle.com/datasets/austinreese/craigslist-carstrucks-data) |
| **Original size** | 295,451 rows x 41 columns (1.16 GB) |
| **After cleaning** | 276,075 rows x 30 columns |
| **In this repository** | 50,000-row cleaned sample (`dataset/vehicles_cleaned_sample.csv`, 12 MB) |

The full `vehicles.csv` file is too large for GitHub, so a random cleaned sample is included.

## Technologies and Libraries

Python 3, Jupyter Notebook, Pandas, NumPy, Matplotlib, Seaborn, Streamlit

## Project Workflow

1. Dataset selection and loading
2. Data understanding (shape, data types, missing values)
3. Data cleaning (missing values, duplicates, data types, renaming, invalid values)
4. Exploratory data analysis and statistics (mean, median, mode, standard deviation, variance, correlation)
5. 10 visualizations
6. Insights and conclusion
7. Interactive Streamlit dashboard (bonus)

## Data Cleaning Summary

| Problem | Solution |
| --- | --- |
| 4 columns more than 90% empty | Dropped |
| 7 columns of unique links or IDs | Dropped |
| Missing categories (condition, color, drive and others) | Filled with "Unknown" |
| Missing odometer values | Filled with the median |
| Tiny gaps in year, location, title | Rows removed |
| 57 duplicate listings | Removed |
| Wrong data types (date as text, year as decimal) | Converted |
| Fake prices, impossible odometer and year values | Removed |

## Major Findings

- Prices are right-skewed: the median price is **$12,995**, while the mean is **$17,867**.
- Odometer has the strongest link with price (correlation **-0.48**), followed by model year (**0.34**).
- Ford, gas, automatic and SUV listings dominate the market.
- Diesel cars (average **$37,061**) and trucks (median **$25,763**) have the highest prices.
- Newer cars cost much more, with average prices rising to about **$40,000** for the newest model years.

## Visualizations

<table>
  <tr>
    <td><img src="images/visualization_01.png" alt="Histogram of car prices" width="400"></td>
    <td><img src="images/visualization_02.png" alt="Average price by brand" width="400"></td>
  </tr>
  <tr>
    <td><img src="images/visualization_03.png" alt="Average price by model year" width="400"></td>
    <td><img src="images/visualization_04.png" alt="Price vs odometer" width="400"></td>
  </tr>
  <tr>
    <td><img src="images/visualization_05.png" alt="Price by body type" width="400"></td>
    <td><img src="images/visualization_06.png" alt="Correlation heatmap" width="400"></td>
  </tr>
  <tr>
    <td><img src="images/visualization_07.png" alt="Cars by fuel type" width="400"></td>
    <td><img src="images/visualization_08.png" alt="Transmission share" width="400"></td>
  </tr>
  <tr>
    <td><img src="images/visualization_09.png" alt="Pair plot" width="400"></td>
    <td><img src="images/visualization_10.png" alt="Price by fuel type" width="400"></td>
  </tr>
</table>

## Streamlit Dashboard

The dashboard (`app/app.py`) uses the 50,000-row cleaned sample and includes:

- Dataset overview: total records, total columns, average and median price
- Sidebar filters: manufacturer, fuel type, price range and model year
- Summary statistics and key insights that update with the filters
- Interactive charts: histograms, scatter plot, correlation heatmap, brand bar chart, fuel count plot and body type box plot

## How to Run

1. Clone this repository.
2. Install the libraries:

```
pip install -r requirements.txt
```

1. Open the analysis notebook:

```
jupyter notebook
```

Then open `notebook/Task_01_Data_Analysis.ipynb`. To rerun the full analysis, download `vehicles.csv` from Kaggle and place it in the `dataset` folder.

1. Run the dashboard:

```
streamlit run app/app.py
```

## Project Structure

```
Task_01_AI_ML/
    dataset/        cleaned 50,000-row sample
    notebook/       Task_01_Data_Analysis.ipynb
    images/         visualization_01.png to visualization_10.png
    report/         Task_01_Report.pdf
    app/            app.py (Streamlit dashboard)
    requirements.txt
    README.md
```

## Report

The full PDF report is in [`report/Task_01_Report.pdf`](report/Task_01_Report.pdf).

## Author

**Bilal Khalid**
