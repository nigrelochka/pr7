s=input()
k=''
for i in range(len(s)):
    if (i+1)%3==0:
        k+=s[i]
print(k)