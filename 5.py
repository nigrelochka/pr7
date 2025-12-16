from math import cbrt #куб корень
x=int(input())
a=[]
for i in range(1,int(cbrt(x))+1):
    a.append(i*i*i)
print(*a)