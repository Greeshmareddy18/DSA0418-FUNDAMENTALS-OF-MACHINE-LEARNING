import matplotlib.pyplot as plt

m = ['Jan','Feb','Mar','Apr','May','Jun']
s = [12000,15000,14000,17000,20000,18000]

plt.subplot(3,1,1); plt.plot(m,s)
plt.subplot(3,1,2); plt.scatter(m,s)
plt.subplot(3,1,3); plt.bar(m,s)

plt.show()
