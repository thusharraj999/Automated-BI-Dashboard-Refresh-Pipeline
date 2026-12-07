# Automated BI Dashboard Refresh Pipeline

## Project Overview

An end-to-end Business Intelligence automation project that extracts retail data from MySQL, performs data quality checks, cleans and transforms the data using Python, loads the processed data back into MySQL, and supports business performance reporting through Power BI.

The project demonstrates data cleaning, SQL analysis, Python automation, database integration, logging, and interactive dashboard development.

## Dashboard Preview

![Automated BI Dashboard](screenshots/dashboard_overview.png)

## Technology Stack

- **Python:** Data extraction, cleaning, validation, and automation.
- **Pandas:** Data manipulation and transformation.
- **MySQL:** Database storage.
- **SQL:** Business analysis and reporting queries.
- **Power BI:** Interactive dashboard and DAX measures.
- **SQLAlchemy:** Python–MySQL integration.
- **Logging:** Pipeline execution monitoring.

## Project Workflow

1. Extract data from MySQL.
2. Check data quality, missing values, and duplicates.
3. Clean and transform the dataset using Python.
4. Verify the cleaned dataset.
5. Load cleaned data into MySQL.
6. Execute SQL business analysis queries.
7. Connect Power BI to MySQL.
8. Visualize business performance through an interactive dashboard.

## Dataset

- Source: Superstore retail dataset.
- Records: 9,994
- Columns: 21
- Date range: January 2014 – December 2017.

## Python Automation

The automated pipeline includes:

- `extract_data.py`
- `check_data_quality.py`
- `clean_data.py`
- `verify_cleaned_data.py`
- `load_data_to_mysql.py`
- `pipeline_logger.py`
- `run_pipeline.py`

The pipeline records execution information and errors in a log file.

## SQL Business Analysis

The SQL analysis covers:

- Overall sales and profit.
- Category performance.
- Regional performance.
- Monthly sales trends.
- Top-selling products.
- Loss-making products.
- Customer performance.
- Shipping performance.
- Discount profitability.
- Customer segment analysis.
- Category profit margins.

## Power BI Dashboard

The interactive dashboard includes:

### KPI Cards
- Total Sales
- Total Profit
- Total Orders
- Profit Margin
- Average Order Value

### Visualizations
- Sales by Category
- Sales by Region
- Monthly Sales Trend
- Profit by Category
- Top 10 Products by Sales
- Profit by Segment
- Sales and Profit by Ship Mode
- Monthly Sales Matrix

### Interactive Filters
- Region
- Category
- Year

## Key Business Findings

- Total Sales: $2,297,200.86
- Total Profit: $286,397.02
- Total Orders: 5,009
- Profit Margin: 12.47%
- Average Order Value: $458.61
- Technology generated the highest category profit.
- Furniture had a comparatively low profit margin.
- Higher discount levels were associated with significant losses.

## How to Run the Project

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies using `pip install -r requirements.txt`.
4. Configure your local MySQL connection using a `.env` file.
5. Run the pipeline using `python python_scripts/run_pipeline.py`.
6. Open the Power BI file in Power BI Desktop and configure your MySQL connection if required.

## Skills Demonstrated

Python | SQL | MySQL | Power BI | DAX | Data Cleaning | Data Quality | ETL | Automation | Business Intelligence | Data Visualization

---

**Project Type:** Data Analytics / Business Intelligence  
**Author:** Data Analyst Portfolio Project