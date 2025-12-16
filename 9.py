n,k,r=map(int,input().split(' '))
c=1
k=k/100
while n<r:
    c+=1
    n=n+(n*k)
print(c)
