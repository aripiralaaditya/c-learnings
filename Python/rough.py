x=[2,4,3,5,1]
c=0
for i in range(0,len(x)-1):
    for j in range(i+1,len(x)):
        if x[i]>2*x[j]:
            c=c+1
print(c)
            