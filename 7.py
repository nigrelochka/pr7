x=int(input())
c=2
a=[]
while c<=x:
    a.append(c)
    c*=2
k=0
for i in range(len(a)):
    if x==a[i]:
        k+=1
if k>0:
    print('верно')
else:
    print('неверно')

