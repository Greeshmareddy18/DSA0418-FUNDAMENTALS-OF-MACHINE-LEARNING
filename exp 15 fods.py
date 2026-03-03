import pandas as pd

# Sample DataFrame (Example)
data = {
    'Post_ID': [101, 102, 103, 104, 105, 106],
    'Likes': [50, 100, 50, 200, 100, 50]
}

df = pd.DataFrame(data)

# Frequency Distribution of Likes
likes_frequency = df['Likes'].value_counts()

print("Frequency Distribution of Likes:")
print(likes_frequency)
