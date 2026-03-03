import pandas as pd

df = pd.DataFrame({
    "PropertyID": [1,2,3,4],
    "Location": ["Chennai","Chennai","Bangalore","Bangalore"],
    "Bedrooms": [3,5,4,6],
    "Area": [1200,2000,1500,2500],
    "Price": [5000000,8000000,6000000,9500000]
})

print("Average Price:\n", df.groupby("Location")["Price"].mean())
print("\n>4 Bedrooms:", df[df["Bedrooms"] > 4].shape[0])
print("\nLargest Area Property:\n", df.loc[df["Area"].idxmax()])
