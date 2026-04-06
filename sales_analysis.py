import pandas as pd
import matplotlib.pyplot as plt

file_name = "data_sales.csv"

data = pd.read_csv(file_name)

data['total_sales'] = data['units_sold'] * data['unit_price']

total_sales_overall = data['total_sales'].sum()
sales_by_product =  data.groupby('product')['total_sales'].sum()
sales_by_region = data.groupby('region')['total_sales'].sum()
sales_by_product_region = data.groupby(['product','region'])['total_sales'].sum()
data['date'] = pd.to_datetime(data['date'])
data['month'] = data['date'].dt.to_period("M")
sales_by_month = data.groupby(['month'])['total_sales'].sum()

print(data.head())
print(data.shape)

print("Total sales overall:", total_sales_overall)
print("\nSales by product:")
print(sales_by_product)
print("\nSales by region:")
print(sales_by_region)
print("\nSales by product and region:")
print(sales_by_product_region)
print("\nSales by month:")
print(sales_by_month)

sales_by_month.plot(kind='bar')
plt.title("Total Sales by Month")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()