'''n=4
p=4
for i in range(1,n*2):
    for j in range(1,n+2):
        if j <=p:
            print(f"*",end=" ")
        else:
            print(f"@",end=" ")
    if i<n:
        p-=1
    else:
        p+=1
    print()
print()
print()
q=1
for i in range(1,n*2):
    for j in range(1,n+2):
        if j >q:
            print(f"*",end=" ")
        else:
            print(f"@",end=" ")
    if i<n:
        q+=1
    else:
        q-=1
    print()

n=int(input())
p=5
q=5
for i in range(1,n*2):
    for j in range(1,n*2+2):
        if j>=p and j<=q:
            print('@',end=" ")
        else:
            print('*',end=" ")
    if i<n:
        p-=1
        q+=1
    else:
        p+=1
        q-=1
    print()'''
n=3
for i in range(1,2*n+1):
    for j in range(1,2*n+1):
        if(j==2*n and i%2==1):
           print(f"{i+1}",end=" ")
        elif(j==1 and i%2==0):
            print(f"{i+1}",end=" ")
        else:
            print(f"{i}",end=" ")
    print()

