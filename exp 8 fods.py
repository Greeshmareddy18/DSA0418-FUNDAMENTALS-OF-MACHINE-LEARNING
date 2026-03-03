import pandas as pd

sales_data = pd.DataFrame({
    "Product": ["Laptop","Mouse","Keyboard","Mouse","Laptop","Mouse","Tablet"],
    "Quantity": [5,10,3,7,2,8,4]
})

# Group by product and sum quantities
top_products = sales_data.groupby("Product")["Quantity"].sum().sort_values(ascending=False).head(5)

print("Top 5 Most Sold Products:\n", top_products)
