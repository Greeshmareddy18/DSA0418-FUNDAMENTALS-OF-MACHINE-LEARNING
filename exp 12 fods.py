import matplotlib.pyplot as plt

m = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
t = [22,24,28,32,35,36,34,33,30,27,24,22]
r = [10,20,30,40,120,150,200,180,140,90,40,20]

plt.subplot(2,1,1); plt.plot(m,t)
plt.subplot(2,1,2); plt.scatter(m,r)

plt.show()
