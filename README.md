# Sales Data Analysis Tool

A Python data analysis project built with pandas and matplotlib for exploring sales performance across products, regions, and months.

## Overview
This project reads a CSV dataset containing sales records and performs basic business analysis to generate useful insights.

The analysis includes:
- calculating total sales for each transaction
- total sales overall
- sales grouped by product
- sales grouped by region
- sales grouped by product and region
- sales grouped by month
- visualizing monthly sales trends with a chart

## Technologies Used
- Python
- pandas
- matplotlib

## Features
- Load structured sales data from CSV
- Create a new calculated column (`total_sales`)
- Aggregate sales data by multiple business dimensions
- Analyze monthly sales performance
- Visualize results using a bar chart

## Dataset Columns
The dataset includes the following fields:
- `date`
- `product`
- `category`
- `region`
- `units_sold`
- `unit_price`

## Calculations Performed
- `total_sales = units_sold * unit_price`
- total revenue across all records
- revenue by product
- revenue by region
- revenue by product and region
- revenue by month

## Project Structure
- `sales_analysis.py`
- `data_sales.csv`
- `requirements.txt`
- `README.md`

## How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```
### 2. Run
python sales_analysis.py