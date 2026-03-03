f = open("sample_text.txt","r")
w = f.read().lower().split()
d = {}
for i in w:
    d[i] = d.get(i,0) + 1
print(d)
