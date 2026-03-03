import numpy as np

sales_data = np.array([50000, 60000, 75000, 90000])

total_sales = np.sum(sales_data)

percentage_increase = ((sales_data[3] - sales_data[0]) / sales_data[0]) * 100

print("Total Sales:", total_sales)
print("Percentage Increase (Q1 to Q4):", percentage_increase, "%")
