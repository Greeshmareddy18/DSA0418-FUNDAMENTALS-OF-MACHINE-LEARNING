import numpy as np

# Columns: Bedrooms, SquareFeet, SalePrice
house_data = np.array([
    [3, 1500, 200000],
    [5, 2500, 350000],
    [4, 1800, 270000],
    [6, 3000, 450000]
])

# Filter houses with more than 4 bedrooms
filtered = house_data[house_data[:,0] > 4]

# Calculate average sale price
avg_price = np.mean(filtered[:,2])

print("Average sale price (bedrooms > 4):", avg_price)
