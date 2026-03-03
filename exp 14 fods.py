import pandas as pd

# Sample DataFrame (Example)
data = {
    'Customer_Name': ['A', 'B', 'C', 'D', 'E', 'F', 'G'],
    'Age': [21, 25, 21, 30, 25, 30, 21]
}

df = pd.DataFrame(data)

# Frequency Distribution of Ages
age_frequency = df['Age'].value_counts()

print("Frequency Distribution of Customer Ages:")
print(age_frequency)
