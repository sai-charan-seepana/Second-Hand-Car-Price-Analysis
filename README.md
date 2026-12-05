# 🚗 Second-Hand Vehicle Price Depreciation Analysis

## 1. Project Overview

The **Second-Hand Vehicle Price Depreciation Analysis** project focuses on analysing used vehicle data to understand how different factors influence vehicle resale prices and depreciation.

Buying and selling second-hand vehicles can be challenging because customers and dealers may not know how much a vehicle's value decreases over time. Factors such as vehicle age, kilometres driven, fuel type, transmission and previous ownership can influence its resale value.

This project uses Python, Pandas, NumPy, Matplotlib, Seaborn and Streamlit to process vehicle data, perform statistical analysis, generate visualizations and present the results through an interactive dashboard.

The application also provides a rule-based resale price estimator to help users calculate an indicative resale value based on vehicle details.

## 2. Problem Statement

The second-hand vehicle market often makes it difficult for dealers and customers to understand how vehicle age, kilometres driven, fuel type, ownership and other factors affect resale value.

Without proper data analysis, estimating the depreciation and resale value of a used vehicle can become difficult.

This project aims to analyse used vehicle data using Python, Pandas and statistical techniques to identify depreciation patterns and resale trends.

An interactive Streamlit dashboard provides visual insights, vehicle comparisons and an estimated resale price to support better decision-making.

## 3. Objectives

The main objectives of this project are:

- To collect and analyse second-hand vehicle data.
- To clean and preprocess the dataset.
- To identify missing values, duplicate records and invalid entries.
- To calculate vehicle age and depreciation percentage.
- To analyse the relationship between vehicle age and selling price.
- To study the influence of kilometres driven on resale value.
- To compare resale prices across different fuel types.
- To analyse the effect of transmission type and ownership.
- To perform statistical analysis using Python.
- To create meaningful graphs and visualizations.
- To develop an interactive dashboard using Streamlit.
- To provide an indicative vehicle resale price estimation feature.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data processing and manipulation |
| NumPy | Numerical calculations |
| Matplotlib | Data visualization |
| Seaborn | Statistical graphs |
| Streamlit | Interactive web application |
| Git | Version control |
| GitHub | Project collaboration and code hosting |

## 5. Dataset Description

The project uses the `car data.csv` dataset containing information about second-hand vehicles.

The dataset contains 301 vehicle records and 9 original attributes.

### Dataset Attributes

| Column | Description |
|---|---|
| Car_Name | Name of the vehicle |
| Year | Manufacturing year |
| Selling_Price | Vehicle selling price |
| Present_Price | Reference or present price |
| Kms_Driven | Total kilometres driven |
| Fuel_Type | Fuel category |
| Seller_Type | Dealer or individual seller |
| Transmission | Manual or automatic |
| Owner | Number of previous owners |

**Note:** Vehicle prices are represented in lakhs of Indian rupees.

The Present_Price column is used as a reference price for calculating the difference between the reference price and selling price. It is not treated as a verified historical purchase price.

## 6. Project Modules

The project is divided into four major modules.

### Module 1: Data Collection and Preprocessing

File: `data_processing.py`

This module handles the loading, cleaning and preparation of the vehicle dataset.

Functions performed:

- Loading the CSV dataset.
- Validating the required columns.
- Removing duplicate records.
- Handling missing values.
- Converting numerical columns into appropriate data types.
- Removing invalid vehicle records.
- Calculating vehicle age.
- Calculating depreciation.
- Calculating depreciation percentage.
- Calculating resale percentage.
- Calculating annual depreciation.

The processed dataset is passed to the other modules for further analysis.

### Module 2: Statistical Analysis

File: `statistical_analysis.py`

This module performs statistical operations to understand vehicle price patterns.

Major operations include:

- Mean calculation.
- Median calculation.
- Mode calculation.
- Standard deviation.
- Variance.
- Minimum and maximum values.
- Fuel type comparison.
- Transmission comparison.
- Seller type comparison.
- Previous ownership analysis.
- Correlation analysis.
- Identification of vehicles with higher resale percentages.

These statistical results help identify patterns and relationships within the dataset.

### Module 3: Data Visualization

File: `visualizations.py`

This module creates graphical representations of the analysed data using Matplotlib and Seaborn.

The project includes the following visualizations:

1. Vehicle Age vs Selling Price.
2. Kilometres Driven vs Selling Price.
3. Fuel Type Comparison.
4. Transmission Comparison.
5. Depreciation Distribution.
6. Vehicle Price Distribution.
7. Correlation Heatmap.
8. Seller Type Comparison.
9. Top 10 Vehicles by Resale Percentage.

These graphs make it easier to understand the relationships between vehicle characteristics and resale prices.

### Module 4: Streamlit Dashboard and Integration

File: `app.py`

This module integrates all the other modules and provides an interactive user interface.

The dashboard includes:

- CSV dataset uploading.
- Fuel type filters.
- Transmission filters.
- Seller type filters.
- Vehicle age filters.
- Overall dashboard statistics.
- Important analytical findings.
- Interactive visualizations.
- Statistical analysis tables.
- Vehicle resale price estimator.
- Processed dataset display.
- CSV file download option.

The dashboard allows users to explore vehicle information without needing to execute individual Python functions manually.

## 7. Working Methodology

The project follows these steps:

**Step 1: Dataset Collection**

A used-car dataset is collected in CSV format.

**Step 2: Data Loading**

The dataset is loaded into Python using Pandas.

**Step 3: Data Cleaning**

Missing values, duplicate records and invalid entries are handled.

**Step 4: Feature Calculation**

Additional attributes such as vehicle age, depreciation percentage and resale percentage are calculated.

**Step 5: Statistical Analysis**

Statistical methods are applied to understand the distribution and relationships between vehicle attributes.

**Step 6: Data Visualization**

Graphs and charts are generated to represent important patterns.

**Step 7: Dashboard Development**

All modules are integrated into a Streamlit application.

**Step 8: Result Interpretation**

Users explore the dashboard and understand vehicle depreciation and resale trends.

## 8. Depreciation Calculations

The project calculates depreciation using the reference price and selling price.

### Depreciation

Depreciation = Present Price − Selling Price

### Depreciation Percentage

Depreciation Percentage = (Depreciation / Present Price) × 100

### Resale Percentage

Resale Percentage = (Selling Price / Present Price) × 100

### Vehicle Age

Vehicle Age = Current Year − Manufacturing Year

### Annual Depreciation

Annual Depreciation = Depreciation / Vehicle Age

For a vehicle with zero age, annual depreciation is set to zero to avoid division by zero.

These calculations help understand the difference between reference prices and observed selling prices.

## 9. Statistical Techniques Used

The project uses different statistical techniques to analyse the dataset.

### Mean

The mean represents the average value of a numerical variable.

### Median

The median represents the middle value after arranging the observations in ascending order.

### Mode

The mode represents the most frequently occurring value.

### Standard Deviation

Standard deviation measures the variation of values around the mean.

### Variance

Variance measures the spread of numerical observations.

### Correlation

Correlation analysis helps identify the strength and direction of relationships between numerical variables.

Correlation indicates association and does not necessarily establish causation.

## 10. Interactive Dashboard Features

The Streamlit dashboard provides five major sections.

### A. Overview

Displays:

- Total number of vehicles.
- Average reference price.
- Average selling price.
- Average depreciation percentage.
- Important analytical findings.
- Top vehicles based on resale percentage.

### B. Visualizations

Displays nine graphs to help users understand vehicle price patterns.

### C. Statistical Analysis

Displays descriptive statistics and category-wise comparisons.

### D. Resale Estimator

Allows users to enter:

- Reference price.
- Manufacturing year.
- Kilometres driven.
- Vehicle condition.

The application calculates an indicative resale price using a rule-based formula.

**Note:** The estimator uses assumed depreciation and condition factors. It is not a trained machine-learning model and does not guarantee the actual market selling price.

### E. Dataset

Displays the processed vehicle records and provides an option to download the filtered dataset as a CSV file.

## 11. Installation and Setup

Follow these steps to run the project locally.

### Prerequisites

- Python 3.9 or above.
- Visual Studio Code or another Python IDE.
- Git.
- Internet connection for installing the required libraries.

### Step 1: Clone the Repository

```bash
git clone https://github.com/USERNAME/Second-Hand-Car-Price-Analysis.git
```

Replace `USERNAME` with the GitHub repository owner's username.

### Step 2: Open the Project Folder

```bash
cd Second-Hand-Car-Price-Analysis
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
streamlit run app.py
```

### Step 5: Open the Dashboard

After executing the command, Streamlit displays a local URL in the terminal.

Open that URL in your web browser to access the application.

Usually, the address is:

```text
http://localhost:8501
```

## 12. Project Folder Structure

```text
Second-Hand-Car-Price-Analysis/
│
├── app.py
│
├── data_processing.py
│
├── statistical_analysis.py
│
├── visualizations.py
│
├── car data.csv
│
├── requirements.txt
│
├── README.md
│
└── .gitignore
```

### File Descriptions

- `app.py` – Main Streamlit dashboard.
- `data_processing.py` – Dataset loading and preprocessing.
- `statistical_analysis.py` – Statistical calculations and comparisons.
- `visualizations.py` – Graph generation.
- `car data.csv` – Original vehicle dataset.
- `requirements.txt` – Required Python libraries.
- `README.md` – Project documentation.
- `.gitignore` – Files excluded from Git tracking.

## 13. Expected Outcomes

The project is designed to provide the following outcomes:

- A cleaned and structured vehicle dataset.
- Calculated vehicle age and depreciation values.
- Statistical summaries of vehicle prices.
- Comparisons between different fuel types.
- Analysis of transmission and ownership categories.
- Graphical representation of depreciation trends.
- An interactive web-based dashboard.
- An indicative resale price estimation feature.
- A downloadable processed dataset.

The actual findings depend on the selected dataset and filters.

## 14. Limitations

- The analysis is based on the available dataset and its limited number of vehicle records.
- The dataset may not represent the entire second-hand vehicle market.
- Vehicle condition, accident history, maintenance records and regional market differences are not included in the original dataset.
- Correlation does not prove causation.
- The resale price estimator uses assumed factors rather than a trained predictive model.
- Actual resale prices may differ from the estimated values.

## 15. Future Enhancements

The project can be improved further by adding:

- Machine-learning-based resale price prediction.
- Larger and more recent vehicle datasets.
- Additional vehicle condition information.
- Brand-wise and model-wise comparisons.
- Location-based price analysis.
- Advanced interactive filtering.
- Real-time vehicle market data integration.
- Improved prediction accuracy through model evaluation.

## 16. Team Contributions

The project was developed collaboratively by four team members.

| Team Member | Responsibility | File |
|---|---|---|
| Member 1 | Data collection and preprocessing | `data_processing.py` |
| Member 2 | Statistical analysis | `statistical_analysis.py` |
| Member 3 | Data visualization | `visualizations.py` |
| Member 4 | Streamlit dashboard and integration | `app.py` |

Each team member contributed to the project through individual development work and GitHub commits.

## 17. Conclusion

The Second-Hand Vehicle Price Depreciation Analysis project demonstrates how Python-based data analysis can be used to understand the factors associated with used vehicle resale prices.

By combining data preprocessing, statistical analysis and visualization techniques, the project provides a structured way to explore depreciation and resale patterns.

The Streamlit dashboard makes the analysis interactive and accessible through a simple web interface. Its filters, graphs, statistical tables and indicative resale price estimator help users explore the available vehicle data and make more informed comparisons.

Overall, this project demonstrates the practical application of data processing, statistics, data visualization and interactive application development.

---

## 18. Acknowledgement

We would like to express our gratitude to our faculty and institution for providing the opportunity to work on this project.

This project helped us gain practical experience in Python programming, data preprocessing, statistical analysis, data visualization, application development and collaborative software development using GitHub.

**Project Title:** Second-Hand Vehicle Price Depreciation Analysis

**Domain:** Data Analytics and Visualization

**Programming Language:** Python

**Application Framework:** Streamlit

**Repository:** GitHub
