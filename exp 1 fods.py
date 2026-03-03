import numpy as np

scores = np.array([
    [85,78,92,88],
    [76,85,89,90],
    [90,88,84,86],
    [70,75,80,85]
])

subjects = ["Math","Science","English","History"]

avg = np.mean(scores, axis=0)
print("Averages:", avg)
print("Highest Average Subject:", subjects[np.argmax(avg)])
