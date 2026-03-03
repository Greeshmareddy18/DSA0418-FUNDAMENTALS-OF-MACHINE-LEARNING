import matplotlib.pyplot as plt

months = ['Jan','Feb','Mar','Apr','May','Jun']
sales = [15000,18000,17000,20000,22000,21000]

plt.plot(months, sales, marker='o')
plt.bar(months, sales, alpha=0.3)

plt.title("Monthly Sales")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.show()
