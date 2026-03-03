import numpy as np

# 3x3 matrix (3 products, monthly sales prices)
sales = np.array([
    [100, 120, 110],
    [200, 210, 190],
    [150, 160, 170]
])

# Calculate overall average price
average_price = np.mean(sales)

print("Average price of all products:", average_price)
