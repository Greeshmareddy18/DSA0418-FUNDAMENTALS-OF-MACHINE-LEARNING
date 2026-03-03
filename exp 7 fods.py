import pandas as pd

# Data
df = pd.DataFrame({
    "CustomerID": [101,102,101,103,102],
    "OrderDate": pd.to_datetime(["2025-01-01","2025-01-03","2025-01-05","2025-01-07","2025-01-10"]),
    "Product": ["Laptop","Mouse","Laptop","Keyboard","Mouse"],
    "Quantity": [1,2,3,1,4]
})

print("Orders per Customer:\n", df.groupby("CustomerID").size())
print("\nAverage Quantity per Product:\n", df.groupby("Product")["Quantity"].mean())
print("\nEarliest Date:", df["OrderDate"].min())
print("Latest Date:", df["OrderDate"].max())
