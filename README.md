\# Used Car Price Analysis: Python Data Analysis \& Visualization



\*\*Devixo Solutions AI/ML Internship Program | Task 01\*\*

\*\*Author:\*\* Bilal



\## Project Objective

Perform a complete data analysis workflow on a real-world used cars dataset: loading, cleaning, exploratory data analysis (EDA), statistical analysis, visualization and insight generation.



\## Dataset Description

Craigslist used car and truck listings with 295,451 rows and 41 columns (price, model year, manufacturer, odometer, fuel, transmission, body type, state and more). After cleaning, the dataset has 276,075 rows. A 50,000-row cleaned sample is included in this repository (`dataset/vehicles\_cleaned\_sample.csv`), because the full file is 1.16 GB.



\## Dataset Source

Kaggle: https://www.kaggle.com/datasets/austinreese/craigslist-carstrucks-data



\## Technologies Used

Python 3, Jupyter Notebook



\## Libraries Used

Pandas, NumPy, Matplotlib, Seaborn



\## Project Workflow

1\. Dataset selection and loading

2\. Data understanding (shape, types, missing values)

3\. Data cleaning (missing values, duplicates, data types, renaming, invalid values)

4\. Exploratory data analysis and statistics (mean, median, mode, standard deviation, variance, correlation)

5\. 10 visualizations (histogram, bar chart, line chart, scatter plot, box plot, heatmap, count plot, pie chart, pair plot, violin plot)

6\. Insights and conclusion



\## Major Findings

\- Prices are right-skewed: the median price is $12,995, while the mean is $17,867.

\- Odometer has the strongest link with price (correlation -0.48), followed by model year (0.34).

\- Ford, gas, automatic and SUV listings dominate the market.

\- Diesel cars (average $37,061) and trucks (median $25,763) have the highest prices.



\## How to Run the Project

1\. Clone this repository.

2\. Install the libraries: `pip install pandas numpy matplotlib seaborn jupyter`

3\. Open `notebook/Task\_01\_Data\_Analysis.ipynb` in Jupyter Notebook.

4\. To rerun the full analysis, download `vehicles.csv` from Kaggle and place it in the `dataset` folder.



\## Author

Bilal

