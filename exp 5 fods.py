import numpy as np

fuel_efficiency = np.array([25, 30, 28, 35])

average_efficiency = np.mean(fuel_efficiency)

# Percentage improvement from first model to last model
percentage_improvement = ((fuel_efficiency[-1] - fuel_efficiency[0]) / fuel_efficiency[0]) * 100

print("Average Fuel Efficiency:", average_efficiency, "mpg")
print("Percentage Improvement:", percentage_improvement, "%")
